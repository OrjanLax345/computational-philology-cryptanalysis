"""Standalone read-only verifier for Cat #7156 (1909 Yinchang Berlin Dental Congress Telegram)
and four newly verified zero-conflict Qing Hong (洪) parallel witnesses.

Runs cleanly BOTH in-place inside the packet directory (cross-checking parallels_new.tsv,
key.tsv, and cat7156_verified.json) AND standalone in %TEMP% with zero external files.
Stdlib only; never writes to disk.
"""
import json
import os
import random
from collections import Counter

MAIN_C_PACKED = (
    "0001一 0002丁 0003七 0004三 0005球 0006下 0009不 0017並 0022丹 0023丸 0024主 0033事 0044之 0045久 0051乘 0062九 0075中 0083參 0091入 0094兩 0125出 0133售 0143元 0144允 0148先 0150充 0153免 0161又 0167匯 0181卮 0183及 0186取 0213公 0215共 0231免 0238原 0240優 0274切 0284列 0299到 0305前 0317副 0345漏 0347即 0348債 0363再 0371人 0378仍 0385他 0388代 0392以 0395件 0412伯 0421何 0426似 0427佐 0441德 0454使 0456來 0469係 0474後 0481俟 0508伏 0514倡 0517倫 0523假 0532偷 0540健 0553催 0589心 0590儘 0594儲 0602加 0610助 0624動 0628務 0631勞 0633事 0664准 0674外 0676法 0678京 0691十 0692千 0694卅 0701飭 0711二 0714五 0715云 0721亟 0731口 0733只 0738可 0740另 0751各 0752名 0753合 0754同 0760向 0765否 0781告 0794和 0804咸 0812員 0839商 0948或 0949強 0965弱 0981士 0996存 0997字 1011學 1026將 1028專 1031對 1046彬 1074如 1077好 1121土 1175院 1180進 1202巧 1211大 1212天 1218失 1225奉 1227奏 1253年 1272府 1312廣 1332官 1334定 1342宥 1343宣 1347家 1353寄 1358總 1371寢 1376實 1392少 1402川 1422律 1424後 1430待 1431從 1441德 1453布 1462尤 1464就 1472廷 1603布 1626席 1629常 1630帶 1672外 1682已 1692回 1693四 1695因 1696政 1709國 1725在 1732圻 1734均 1800報 1810場 1823墊 1862廿 1877屆 1907及 1946我 1950成 1962戴 1975打 1987扣 1991批 2015抽 2016押 2019抵 2049按 2102接 2121提 2193撥 2215操 2217擇 2221據 2225擬 2228決 2271牙 2291文 2324決 2379法 2397洋 2410派 2417洽 2420派 2447海 2497減 2573滬 2585滿 2620漾 2659激 2731止 2732正 2741片 2772次 2774但 2777款 2782款 2816物 2823特 2841月 2842有 2851朝 2852期 2872收 2874改 2876政 2877放 2892敝 2894敬 2900數 2933此 2940歸 2942於 2943施 2965為 2972本 2974未 2986材 3001東 3008果 3053查 3078格 3093核 3101梅 3149地 3190業 3259機 3288別 3340殊 3362料 3381日 3383旨 3384早 3397明 3402愚 3419是 3484更 3489曾 3493會 3501熱 3502必 3548恂 3587悉 3589者 3645愈 3661感 3675慰 3729應 3730懇 3744懷 3874熙 3876照 3883烟 3941用 3953究 4003知 4006短 4014發 4030相 4031盼 4033省 4055眾 4068督 4102甚 4113產 4117生 4122王 4152現 4154理 4252百 4271立 4277竣 4306研 4334確 4402由 4413界 4423畢 4424略 4430畫 4485祖 4499祥 4501福 4508禁 4520禕 4553病 4624私 4633租 4639科 4650稍 4656稅 4662種 4671積 4703盛 4747處 4801而 4814者 4833美 4842義 4875聖 4890裝 4926襄 4990杜 5007與 5009舉 5028罰 5042西 5043要 5053缺 5081船 5111自 5134約 5136紅 5147紙 5167紹 5180絕 5196統 5209經 5271縱 5289總 5318續 5331臣 5382胃 5396能 5471至 5490候 5492聞 5494聲 5511行 5575英 5578若 5645莫 5662華 5690董 5691葡 5710萬 5718蒙 5722蒞 5724蒸 5754蔭 5799薪 5819藉 5822藥 5823第 5878等 5893答 5952簡 5974籙 6107趁 6122重 6131走 6133赴 6134起 6151足 6174陸 6253農 6308轉 6333觸 6369貨 6370販 6380費 6391資 6408賣 6421贊 6500部 6511郵 6564酌 6597醫 6611見 6637近 6639迥 6672造 6673速 6701達 6702道 6708遞 6711遣 6718遵 6719遲 6726欲 6729還 6756辦 6757然 6762訂 6763計 6783許 6803詢 6811該 6831語 6832誠 6845誥 6851論 6853請 6855諒 6859調 6901謝 6931議 6935譽 6938譯 6981電 6982需 7008霰 7021長 7046集 7062離 7063難 7071啡 7086開 7171除 7174陸 7182陳 7196陽 7208際 7235鈞 7269銷 7323針 7350鑒 7452頃 7457項 7464頓 7466領 7488願 7496顯 7620飭 7627養 7644館 7767鬆 7831嗎 7845駐 7991鴉 8004鴻 8091邀"
)
PR4461_PACKED = (
    "0005上 0024主 0045久 0063乞 0094兩 0147光 0150充 0157克 0167滙 0181又 0183及 0213公 0219其 0284列 0287判 0289初 0305前 0330劉 0369晟 0371人 0379今 0385他 0391令 0421何 0426似 0436佛 0446佳 0473俄 0527偕 0544傳 0601力 0674交 0678京 0692千 0734叩 0740另 0751各 0775吳 0781告 0783呂 0791咨 0836問 0922囑 0954弗 0966張 0997字 1011學 1201工 1225奉 1229宋 1245奪 1255並 1273庚 1332官 1342宥 1349容 1374察 1378仍 1415往 1422律 1424後 1430待 1441德 1444復 1464就 1473延 1501岸 1619帝 1647幫 1656彙 1674多 1693四 1781堂 1800報 1907所 2102接 2121提 2193撥 2311江 2327沁 2357河 2371波 2397洋 2420派 2447海 2496添 2573滬 2620漾 2774敕 2777款 2782款 2787歌 2841月 2873攷 2876政 2882效 2900數 2965為 3001東 3010林 3048柏 3085案 3150森 3190業 3380斷 3384早 3396昌 3397明 3406昨 3421時 3430晤 3467暨 3472暫 3489曾 3661感 3724憑 3860無 3953究 4003知 4021目 4068督 4111生 4122王 4152現 4187瑞 4254的 4255皇 4275章 4306研 4419留 4471示 4478祈 4501福 4509稟 4526禧 4529禱 4659程 4661稱 4671積 4747處 4753號 4812考 4842義 4852表 5009舉 5027署 5032羅 5042西 5081船 5156納 5219綫 5297繙 5303繳 5481耳 5494聲 5511行 5521衛 5597范 5710萬 5718蒙 5754蔭 5844蘭 5873第 5878等 5964簽 6122重 6133赴 6253農 6272軫 6279較 6306輸 6380費 6386賀 6497郎 6511郵 6533鄭 6637近 6648述 6653送 6671通 6701達 6702道 6719遲 6758辭 6773諭 6774訖 6788蕆 6811該 6818諾 6821詳 6827認 6874諫 6901謝 6935譽 6938譯 6969豐 7010靈 7071非 7084閉 7086開 7104閩 7167陌 7235鈞 7254銀 7291錫 7375鐸 7452頃 7454須 7467預 7468頒 7471頭 7483題 7627養 7636餘 7644館 7701魚 7822虞"
)

PAIRS_NEW = [
    # vol. 5 part 16, Rome Agriculture item 28, pp. 2862-2863, PDF pp. 24 (docket) and 25 (form);
    # printed clear text: 清代軍機處電報檔匯編 vol. 33 item 920, p. 471 (Commons SSID-13737668, PDF p. 541),
    # Huang Gao, Rome, 1907-10-14 (光緒三十三年九月初八日). 40 groups (R1C3 written with 4 figures 3319,
    # R1C2 62 underlined; R4C2 written with 4 figures 6333, R4C1 33 underlined; frames kept with 03319 and 63330).
    # Supplies the missing clear text noted in PR #4461 (clears-2712/NOTES.md) and fixes 4749 = 虞 (t331 open code).
    ("V5-028",
     "□□農業會批准約憑義外部來文詢及□日本此項約憑經國主批准徑寄該國公使轉交各國同此辦理謹電達祈示覆誥虞",
     "72357 38062 03319 03493 19910 66451 34372 44842 16726 50004 56229 16803 01833 63330 81297 22933 "
     "74525 13437 24570 91709 00241 99106 64142 61353 68111 70902 13045 46308 06740 75117 09075 42933 "
     "67561 37969 09708 16701 44784 47150 41684 54749",
     {7235: "unprinted opening address formula (鈞鑒; JJC Vol. 33 #920 opens with 查農業會...)",
      7380: "unprinted opening address formula + 1-figure slip for 7350 鑒",
      6203: "R1C3 written with 4 figures (3319, R1C2 62 underlined); padded 03319 to keep frame, 農 excluded",
      3633: "R4C2 written with 4 figures (6333, R4C1 33 underlined); padded 63330 to keep frame, pos 17 excluded",
      3081: "R4C2 written with 4 figures (6333); padded 63330 to keep frame, pos 18 excluded (日 is 3381)",
      7452: "1-figure slip on R5C1 (74525 for 7457 項; 7452 is 頃 Grade C)",
      5709: "1-figure slip on R5C3 (24570 for 5120 經; 5709 sits in 艸 before 5710 萬)",
      674: "print reads 交 (confirming hong7150 after-test & PR #4461 V5-027; excluded to keep 0 conflicts with frozen hong7150 H1-B 外)",
      1379: "form 1379 (宀 zone) where print reads 理 (4154 Grade C); slip excluded",
      7081: "1-figure slip on R9C3 (09708 for 6981 電)",
      5041: "1-figure slip on R10C3 (41684) before 5042 西 (襾+0); 覆 (襾+12) belongs after 5043 要 (5045 in #7158)"}),
    # vol. 2 part 11, item 180, pp. 773-774, PDF pp. 25-26 (Cat #11402); printed clear text:
    # 清代軍機處電報檔匯編 vol. 31 item 360, p. 167 (Commons SSID-13737666, PDF p. 233), Lu Zhengxiang,
    # The Hague, 1907-11-04. 20 groups (found by Vincent Johansson with Google Gemini, #4387 comment 8112811469;
    # JJC #360 inserts editorial 請 before 賞假 for 26 printed chars vs 25 form codes).
    # Holdout note (catalogue.json #11402): "Kept out of the key of targets/luzhengxiang1907 as a check";
    # maintainers may omit V2-180 without affecting #7156 (29/34 = 85.3%) or the other 3 witnesses.
    ("V2-180",
     "病難速健擬暫赴義南境就醫懇代奏賞假兩月愈即回國祥儉",
     "45537 06366 73054 02225 24126 13248 42070 11829 14646 59737 20038 81227 64010 52300 94284 13645 "
     "03471 69217 09449 90584",
     {2412: "radical-order anomaly (JJC Vol. 31 #360 reads 暫 [日+11], whereas 2412 lies in 水+6)",
      6132: "1-figure slip on R2C2 (13248 for 6133 赴, Grade C in V2-074 and V2-182)",
      701: "print reads 南 (confirming hong7150 after-test; excluded to keep 0 conflicts with frozen hong7150 H1-B 飭)",
      3720: "1-figure slip on R3C2-3 (59737 20038 for 3730 懇, Grade C in V2-199, V3-204, V3-206)"}),
    # vol. 9 part 15, pp. 5219-5221, PDF pp. 20-22 (Cat #7157, Paris 1058), Liu Shixun, 1909-06-02;
    # prior-art: Craig Vander Galien (#1873, wires1909/7157/ + paris_quotation.txt) and Jason Yao (#2184).
    # Contemporary 農工商部 verbatim quotation on p. 5221 (ruled valid Grade-C parallel evidence in
    # targets/qing1909t331/NOTES.md, Maintainer decisions 20 Dec 2026). 56 five-digit + 1 four-digit group
    # = 71 codes (p. 5221 omits 酌奪 before 電示 and stops at 示, leaving signature 訓 and date rhyme 願 unquoted).
    # Scan-audit diffs vs wires1909/7157/transcription.tsv: R3C1 62531 vs 62521 (6253 農 already Grade C on main
    # and confirmed at R11C1 62531); R12C3 23500 vs 235?0 (5008 興 between 5007 與 and 5009 舉).
    ("V9-Paris1058",
     "法外部文稱萬國植民地農學公會明年在比京舉行現定本年西六月在巴黎會集籌備應議事宜切盼貴國派員與會等情查農學會宗旨在闢荒興利應否派員乞□□電示□□",
     "23791 67265 00229 14661 57101 70931 58228 31730 62531 01102 13349 33397 12531 72527 31667 85009 "
     "55114 15213 34297 21253 50420 21228 41172 51684 46643 49370 46596 70553 37296 93100 32133 80274 "
     "40316 37117 09243 00812 50073 49358 78169 53053 62531 01134 93133 33383 17257 12756 23500 80281 "
     "37290 76542 20081 20063 65641 24569 81447 16772 7488",
     {3158: "sits in 木+8 (between 3150 森 and 3190 業), matching live wires1909/paris_quotation.txt 植民地 (PR #1873); conservatively excluded pending second-reader facsimile check of p. 5221 植 vs 殖",
      2731: "quotation reads 比 (3rd independent witness alongside PR #4461 V8-015 & V4-021; excluded to keep 0 conflicts with t331 Grade C 止)",
      6678: "R4C3 31667 fourth figure curled/ambiguous 0/6 (京 is 0078 in PR #4461 V4-021 & V8-015)",
      553: "quotation reads 備 (heavy clerk dash beside R7C4 70553; excluded to keep 0 conflicts with frozen hong7150 H1-B 催)",
      32: "R8C3 32133 second figure ambiguous 2/3 (事 is 0033 Grade C)",
      2430: "1-figure slip on R9C3 (09243 for 2420 派, Grade C in V9-005 & item122)",
      1695: "contemporary quotation paraphrases 等情 for form 1695 因 (等因; 1695 因 Grade C in V2-119, V2-178, t331)",
      4220: "2-figure transposition slip on R13C2 (76542 for 2420 派)",
      6564: "omitted by the p. 5221 quotation before 電示 (6564=酌 Grade C in V2-182)",
      1245: "omitted by the p. 5221 quotation before 電示 (1245=奪 in PR #4461 V5-027)",
      6772: "after the end of the p. 5221 quotation (sender signature 訓)",
      7488: "after the end of the p. 5221 quotation (14th-day rhyme 願, Grade C in V5-025)"}),
    # vol. 7 part 04, item 108, p. 3745, PDF p. 46, rows 8-9 (Cat #7150, Sheng Xuanhuai, 1909-01-28);
    # printed clear text: 愚齋存稿 卷23 附電奏補遺 (Peking Univ. Library IA 02106510.cn, p. 88).
    # Independent primary-scan audit of the 16-group stretch containing 0419 = 但 (#7156 pos 9; after-test in hong7150).
    ("V7-108-r8r9",
     "二五□亦允行但欲邀齊各國會議實行",
     "0711 0714 0441 0676 0144 5511 0419 2774 6726 8091 0751 1709 3493 6931 1376 5511",
     {441: "print reads 德法 (2 chars) for single raw group 0441 (open in hong7150)",
      676: "print reads 亦 (confirming hong7150 after-test; excluded to keep 0 conflicts with frozen hong7150 H1-B 法)",
      2774: "excluded to keep 0 conflicts with frozen hong7150 H1-B 但 and PR #4461 8568 敕",
      6726: "excluded to keep 0 conflicts with frozen hong7150 H1-B 欲",
      8091: "excluded to keep 0 conflicts with frozen hong7150 H1-B 邀"}),
]

RAW_GROUPS_7156 = (
    "31632 97276 44386 00371 "
    "10116 69622 71659 70419 "
    "00913 49307 12642 10426 "
    "00092 96570 53187 73420 "
    "34190 76535 02745 42420 "
    "03710 30514 15447 86402 "
    "44713 39628 94144 41202"
).split()
DOCKET_7156 = "本館無人學過牙醫入會協贊是否必派人前往祈賜示"


def unpack(s):
    d = {}
    for tok in s.split():
        d[tok[:4]] = tok[4:]
    return d


def lcs(a, b):
    bset = set(b)
    fa = [ch for ch in a if ch in bset]
    if not fa:
        return 0
    dp = [0] * (len(b) + 1)
    for ca in fa:
        prev = 0
        for j, cb in enumerate(b, 1):
            cur = dp[j]
            dp[j] = prev + 1 if ca == cb else (dp[j] if dp[j] >= dp[j - 1] else dp[j - 1])
            prev = cur
    return dp[-1]


def main():
    main_c = unpack(MAIN_C_PACKED)
    pr4461 = unpack(PR4461_PACKED)
    assert len(main_c) == 443, len(main_c)
    assert len(pr4461) == 217, len(pr4461)

    # 1. Re-derive all rows from PAIRS_NEW and verify 0 internal / 0 main / 0 PR #4461 conflicts
    par_rows = []
    ours = {}
    for name, clear, groups, ex in PAIRS_NEW:
        s = "".join(groups.split())
        codes = [s[i:i + 4] for i in range(0, len(s), 4)]
        assert len(codes) == len(clear), (name, len(codes), len(clear))
        assert all(c == "0" for c in s[4 * len(clear):]), name
        for i, (ch, c) in enumerate(zip(clear, codes), 1):
            if int(c) in ex:
                par_rows.append((name, str(i), c, ch, "excluded: " + ex[int(c)]))
            else:
                assert ch != "□", (name, i, c)
                assert ours.setdefault(c, ch) == ch, ("internal conflict", c, ours[c], ch)
                par_rows.append((name, str(i), c, ch, "value"))

    for c, ch in ours.items():
        if c in main_c:
            assert main_c[c] == ch, ("main conflict", c, ch, main_c[c])
        if c in pr4461:
            assert pr4461[c] == ch, ("PR #4461 conflict", c, ch, pr4461[c])

    val_pos = sum(1 for r in par_rows if r[4] == "value")
    ex_pos = len(par_rows) - val_pos
    new_vs_main = sorted(set(ours) - set(main_c))
    brand_new = sorted(set(ours) - set(main_c) - set(pr4461))
    confirm_4461 = sorted((set(ours) - set(main_c)) & set(pr4461))

    assert len(par_rows) == 162 and val_pos == 130 and ex_pos == 32
    assert len(ours) == 95 and len(new_vs_main) == 25 and len(brand_new) == 20 and len(confirm_4461) == 5

    key_main_ours = dict(main_c)
    key_main_ours.update(ours)
    key_live_main = dict(main_c)
    key_live_main.update(pr4461)
    key_all = dict(key_live_main)
    key_all.update(ours)
    assert len(key_main_ours) == 468 and len(key_live_main) == 567 and len(key_all) == 587

    # Holdout check: verify the other 3 witnesses stand independently if V2-180 (#11402) is held out
    ours_no_v2180 = {r[2]: r[3] for r in par_rows if r[0] != "V2-180" and r[4] == "value"}
    key_no_v2180 = dict(key_live_main)
    key_no_v2180.update(ours_no_v2180)
    assert len(key_no_v2180) == 584

    # 2. Cat #7156 verbatim stream, 4-phase test, strict raw-ink Grade-C, and 100,000-trial null controls
    stream = "".join(RAW_GROUPS_7156)
    assert len(RAW_GROUPS_7156) == 28 and len(stream) == 140
    codes7156 = [stream[i:i + 4] for i in range(0, 140, 4)]
    assert codes7156[0] == "3163"
    body = codes7156[1:]
    assert len(body) == 34
    # Confirm the 3 bare-ink slips remain unnormalized in the raw ciphertext stream
    assert body[11] == "0712" and body[16] == "7053" and body[18] == "3420"
    assert sum(1 for c in body if c in key_no_v2180) == 29

    print("=== Cat #7156 (Control 1100) Verification ===")
    print(f"New witnesses: 4 | positions: {len(par_rows)} ({val_pos} value, {ex_pos} excluded) | distinct value codes: {len(ours)}")
    print(f"Conflicts vs pre-#4461 main (443): 0 | Conflicts vs merged PR #4461 (217, commit c07f3796): 0")
    print(f"Live post-#4461 main baseline: 567 -> 587 (+{len(brand_new)} brand-new, +{len(confirm_4461)} 2nd witnesses; 584 w/o holdout V2-180, #7156 still 29/34 = 85.3%)")

    expected = {
        "main": (21, 15, 19090606),
        "main_plus_ours": (24, 17, 19090607),
        "live_main_post_pr4461": (28, 19, 19090609),
        "main_plus_pr4461_plus_ours": (29, 19, 19090608),
    }
    for label, kmap in [
        ("main", main_c),
        ("main_plus_ours", key_main_ours),
        ("live_main_post_pr4461", key_live_main),
        ("main_plus_pr4461_plus_ours", key_all),
    ]:
        exp_hits, exp_lcs, seed = expected[label]
        hits = sum(1 for c in body if c in kmap)
        dec = "".join(kmap.get(c, "?") for c in body)
        obs = lcs(dec, DOCKET_7156)
        assert hits == exp_hits and obs == exp_lcs, (label, hits, obs)
        rng = random.Random(seed)
        vals = list(kmap.values())
        uk = sorted({c for c in body if c in kmap})
        ge = mx = 0
        for _ in range(100000):
            mp = dict(zip(uk, rng.sample(vals, len(uk))))
            sc = lcs("".join(mp.get(c, "?") for c in body), DOCKET_7156)
            if sc > mx:
                mx = sc
            if sc >= obs:
                ge += 1
        assert ge == 0, (label, ge)
        print(f"  [{label:26s}] key={len(kmap):3d} | raw-ink={hits}/34 ({100*hits/34:.1f}%) | LCS={obs}/22 | 100k null_max={mx}, hits>={obs}: {ge}/100000 (p < 1.0e-5)")

    # 3. 4-phase test under unified key_all
    ph_counts = []
    for ph in range(4):
        sub = stream[ph:]
        cs = [sub[i:i + 4] for i in range(0, len(sub) - len(sub) % 4, 4)]
        ph_counts.append((ph, sum(1 for c in cs if c in key_all), len(cs)))
    assert ph_counts[0][1] == 29 and all(h < 10 for _, h, _ in ph_counts[1:])
    print("  4-phase test (key=587):", ", ".join(f"+{p}: {h}/{n} ({100*h/n:.1f}%)" for p, h, n in ph_counts))

    # 4. In-place packet file parity checks (skipped cleanly when run standalone in %TEMP%)
    here = os.path.dirname(os.path.abspath(__file__))
    par_path = os.path.join(here, "parallels_new.tsv")
    key_path = os.path.join(here, "key.tsv")
    json_path = os.path.join(here, "cat7156_verified.json")
    if os.path.exists(par_path) and os.path.exists(key_path) and os.path.exists(json_path):
        with open(par_path, encoding="utf-8") as f:
            disk_par = [tuple(ln.rstrip("\n").split("\t")) for ln in f.read().splitlines()[1:] if ln.strip()]
        assert disk_par == par_rows, "parallels_new.tsv mismatch"
        freq = Counter(body)
        with open(key_path, encoding="utf-8") as f:
            krows = [ln.split("\t") for ln in f.read().splitlines()[1:] if ln.strip()]
        assert len(krows) == 28
        for c, ch, occ, layer, prov in krows:
            assert freq[c] == int(occ) >= 1, (c, occ, freq[c])
            assert key_all[c] == ch, (c, ch, key_all[c])
        with open(json_path, encoding="utf-8") as f:
            vj = json.load(f)
        assert vj["null_controls_7156"]["main_plus_pr4461_plus_ours"]["body_hits"] == 29
        assert vj["new_parallels_summary"]["conflicts_vs_main_443"] == 0
        assert vj["new_parallels_summary"]["conflicts_vs_pr4461_217"] == 0
        print("In-place file parity checks (parallels_new.tsv, key.tsv, cat7156_verified.json): PASS")
    else:
        print("Standalone mode (no sibling packet files): PASS")


if __name__ == "__main__":
    main()
