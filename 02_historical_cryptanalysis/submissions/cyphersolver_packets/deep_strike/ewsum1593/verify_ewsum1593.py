#!/usr/bin/env python3
"""Standalone read-only verifier for the ewsum1593 bare-ink audit (Cat #8924, #8925, #8926, #8928).

MIT License (Scoped): Copyright (c) 2026 Vincent Johansson, assisted by Google Gemini (via Google Antigravity).
Runs cleanly with `python -W error -B verify_ewsum1593.py` both in-place and in an empty temporary directory.
"""
from __future__ import annotations

import csv
import hashlib
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict

EMBEDDED_KEY_TSV = 'token\tkind\tvalue\tsource_scans\tocc_8924\tocc_8925\tocc_8926\tocc_8928\ttotal_occ\tattestation\tnotes\nTL_0\tletter\ta\t074,086,012r1\t13\t17\t19\t3\t52\tge2x\t┌ no dot\nTLB_0\tletter\tb\t074,086,012r1\t10\t4\t6\t1\t21\tge2x\t[ no dot\nLB_0\tletter\tc\t074,086,012r1\t25\t13\t14\t4\t56\tge2x\t└ no dot\nTLR_0\tletter\td\t074,086,012r1\t26\t22\t22\t7\t77\tge2x\t⊓ no dot\nTBLR_0\tletter\te\t074,086,012r1\t109\t72\t86\t25\t292\tge2x\t□ no dot\nLBR_0\tletter\tf\t074,086,012r1\t6\t1\t1\t1\t9\tge2x\t⊔ no dot\nTR_0\tletter\tg\t074,086,012r1\t10\t8\t14\t3\t35\tge2x\t┐ no dot\nTRB_0\tletter\th\t074,086,012r1\t17\t9\t11\t2\t39\tge2x\t] no dot\nBR_0\tletter\ti\t074,086,012r1\t20\t20\t22\t1\t63\tge2x\t┘ no dot (i/j)\nTL_1\tletter\tk\t074,086,012r1\t10\t10\t3\t2\t25\tge2x\t┌ 1 dot\nTLB_1\tletter\tl\t074,086,012r1\t13\t13\t16\t6\t48\tge2x\t[ 1 dot\nLB_1\tletter\tm\t074,086,012r1\t17\t8\t10\t3\t38\tge2x\t└ 1 dot\nTLR_1\tletter\tn\t074,086,012r1\t58\t35\t48\t11\t152\tge2x\t⊓ 1 dot\nTBLR_1\tletter\to\t074,086,012r1\t31\t27\t28\t5\t91\tge2x\t□ 1 dot\nLBR_1\tletter\tp\t074,086,012r1\t4\t4\t8\t0\t16\tge2x\t⊔ 1 dot\nTRB_1\tletter\tr\t074,086,012r1\t21\t14\t14\t6\t55\tge2x\t] 1 dot\nBR_1\tletter\ts\t074,086,012r1\t24\t29\t28\t4\t85\tge2x\t┘ 1 dot\nTL_2\tletter\tt\t074,086,012r1\t37\t29\t33\t10\t109\tge2x\t┌ 2 dots\nTLB_2\tletter\tu\t074,086,012r1\t25\t15\t14\t3\t57\tge2x\t[ 2 dots (u/v)\nLB_2\tletter\tw\t074,086,012r1\t5\t5\t11\t4\t25\tge2x\t└ 2 dots\nTLR_2\tletter\tx\t074,086,012r1\t1\t1\t0\t0\t2\tge2x\t⊓ 2 dots\nTBLR_2\tletter\ty\t074,086,012r1\t13\t7\t6\t3\t29\tge2x\t□ 2 dots\nNULL_BOXV\tnull\t\t074,086\t23\t0\t8\t0\t31\tge2x\tbox with vertical central bar\nNULL_BOXH\tnull\t\t074,086\t7\t0\t1\t0\t8\tge2x\tbox with horizontal central bar\nNULL_TRBV\tnull\t\t074,086\t12\t0\t4\t0\t16\tge2x\t] with vertical bar\nNULL_LBRH\tnull\t\t074,086\t16\t3\t10\t2\t31\tge2x\t⊔ with horizontal bar\nNULL_TLRH\tnull\t\t074,086\t32\t6\t10\t4\t52\tge2x\t⊓ with horizontal bar\nNULL_TLBV\tnull\t\t074,086\t22\t3\t13\t2\t40\tge2x\t[ with vertical bar\nNULL_REV_E\tnull\t\t074,086\t4\t0\t10\t0\t14\tge2x\treversed E / ∃\nNULL_SHIN\tnull\t\t074,086\t8\t2\t10\t3\t23\tge2x\tШ (trident/E-up)\nNULL_E\tnull\t\t074,086\t13\t3\t15\t2\t33\tge2x\tE\nNULL_M\tnull\t\t074,086\t35\t6\t16\t2\t59\tge2x\tm (square m)\nNULL_F\tnull\t\t074,086\t36\t6\t23\t5\t70\tge2x\tF\nNULL_REV_F\tnull\t\t074,086\t10\t0\t6\t0\t16\tge2x\treversed F\nNULL_LBAR\tnull\t\t074,086\t1\t0\t0\t0\t1\t1x_singleton\tL with crossbar\nNULL_P\tnull\t\t086\t1\t1\t0\t0\t2\tge2x\tsquare p/q/b/d forms on 086\nNOM_GRONINGEN\tplace\tGroningen\t075,090\t0\t0\t0\t1\t1\t1x_singleton\tcircle with central dot\nNULL_B\tnull\t\t086\t20\t1\t10\t3\t34\tge2x\tleft ascender\nNULL_D\tnull\t\t086\t0\t0\t0\t1\t1\t1x_singleton\tright ascender\nNULL_Q\tnull\t\t086\t16\t0\t0\t0\t16\tge2x\tright descender\nNULL_SLASHBOX\tnull\t\t086\t2\t0\t3\t0\t5\tge2x\tdiagonal in square\n[STRUCK]\tcancelled\t\t8924s18\t1\t0\t0\t0\t1\t1x_singleton\tclerk vertical strike-through cancelling a pen slip between c and h in geschieden\n'
EMBEDDED_TOKENS_TSV = 'line_id\tcatalogue\trun\tline\ttoken_count\ttokens\traw_decode\n8924:A.L01\t8924\tA\tA.L01\t16\tNULL_BOXH NULL_BOXH NULL_F NULL_E LB_2 TBLR_2 TRB_0 TBLR_0 TLB_0 TLB_0 TBLR_0 TLR_1 NULL_TLRH NULL_B NULL_REV_F NULL_Q\twyhebben\n8924:A.L02\t8924\tA\tA.L02\t41\tNULL_TLRH NULL_REV_F BR_1 TBLR_0 LB_0 TBLR_1 TLB_2 TRB_1 BR_1 NULL_M NULL_F NULL_M NULL_Q TLB_2 TL_0 TLR_1 BR_1 TBLR_2 TLR_1 NULL_B NULL_TLBV NULL_TLRH NULL_E TBLR_0 TLR_2 LB_0 TBLR_0 TLB_1 TLB_1 TBLR_0 TLR_1 TL_2 BR_0 TBLR_0 NULL_SLASHBOX NULL_B NULL_P NULL_REV_F NULL_F NULL_M NULL_F\tsecoursuansynexcellentie\n8924:A.L03\t8924\tA\tA.L03\t39\tTLB_0 TBLR_0 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 NULL_TRBV NULL_F NULL_F NULL_Q TBLR_0 TLR_1 TLR_0 TBLR_0 BR_1 TL_2 TBLR_0 TLB_1 TLB_1 TBLR_0 TLR_1 NULL_LBAR NULL_SHIN NULL_F NULL_TRBV TLR_0 TBLR_0 TLR_1 TL_2 TLB_2 TBLR_0 TLR_0 TBLR_0 TLR_1 NULL_F NULL_M NULL_BOXV NULL_E\tbecomenendestellendentueden\n8924:A.L04\t8924\tA\tA.L04\t38\tBR_0 TLB_2 TLB_1 TBLR_2 NULL_BOXV NULL_Q NULL_B NULL_TRBV TL_2 TBLR_1 LB_1 TBLR_0 LBR_1 LBR_1 TBLR_0 TLB_1 NULL_F NULL_BOXH NULL_TLRH NULL_REV_F TL_2 TBLR_1 BR_1 TBLR_2 TLR_1 NULL_M NULL_M NULL_B NULL_SLASHBOX LB_1 TBLR_0 TL_2 TL_0 LB_0 TRB_0 TL_2 NULL_E NULL_TLBV\tiulytomeppeltosynmetacht\n8924:A.L05\t8924\tA\tA.L05\t37\tNULL_REV_E NULL_TRBV NULL_TLRH LB_0 TBLR_1 LB_1 LBR_1 TL_0 BR_0 TR_0 TLR_1 BR_0 TBLR_0 TLR_1 NULL_M NULL_F NULL_TLRH NULL_BOXV NULL_B LBR_1 TBLR_0 TRB_1 TLR_0 TBLR_0 TLR_1 NULL_F NULL_LBRH NULL_BOXV NULL_F NULL_TRBV TBLR_0 TLR_1 TLR_0 TBLR_0 TLB_2 TBLR_2 LBR_0\tcompaignienperdenendeuyf\n8924:A.L06\t8924\tA\tA.L06\t39\tTL_2 TBLR_2 TLR_1 TLB_2 TBLR_0 TLR_1 TLR_0 TBLR_0 TLB_1 BR_1 NULL_TLRH NULL_BOXV NULL_F NULL_BOXH TL_2 TBLR_1 NULL_TLRH NULL_TLBV NULL_F TLB_2 TBLR_1 TBLR_0 TL_2 NULL_M NULL_F NULL_M NULL_B TBLR_1 LB_1 TRB_0 TBLR_0 TL_2 TRB_0 TLB_2 BR_0 BR_1 NULL_F NULL_TLRH NULL_Q\ttynuendelstouoetomhethuis\n8924:A.L07\t8924\tA\tA.L07\t39\tLB_1 TBLR_0 TL_2 TR_0 TLR_1 TBLR_1 TR_0 BR_1 TL_0 LB_1 TBLR_0 NULL_BOXV NULL_F NULL_TLRH NULL_TLBV TLR_1 TBLR_1 TBLR_0 TL_2 TLR_0 TRB_1 TLB_2 LBR_0 TL_2 NULL_Q NULL_Q NULL_SHIN NULL_TLBV TL_2 TBLR_0 TLB_2 TBLR_0 TRB_1 BR_1 BR_0 TBLR_0 TLR_1 NULL_SHIN NULL_TLBV\tmetgnogsamenoetdruftteuersien\n8924:A.L08\t8924\tA\tA.L08\t37\tNULL_TLRH NULL_F TLR_1 TBLR_0 LB_1 TBLR_0 TLR_1 NULL_F NULL_REV_F NULL_REV_F NULL_LBRH NULL_B TBLR_1 TBLR_0 LB_0 TL_1 LB_1 TBLR_0 TLR_0 TBLR_0 NULL_BOXV NULL_F NULL_TLRH NULL_TLRH TL_2 LB_2 TBLR_0 TRB_0 TL_0 TLB_1 TLB_2 TBLR_0 NULL_TLRH NULL_M NULL_TLBV NULL_F NULL_BOXV\tnemenoeckmedetwehalue\n8924:A.L09\t8924\tA\tA.L09\t39\tLB_0 TBLR_1 TRB_1 TL_2 TBLR_0 TLB_2 LB_2 TBLR_0 TLR_1 NULL_F NULL_TLRH NULL_E NULL_BOXV NULL_LBRH TBLR_1 LB_1 TLR_0 TBLR_0 TLR_1 TLB_2 BR_0 TL_0 TLR_1 TL_2 NULL_F NULL_LBRH NULL_TLBV NULL_BOXV TLB_2 TL_0 TLR_1 TRB_1 TLB_2 TLR_1 TBLR_0 TLR_1 NULL_Q NULL_BOXV NULL_SHIN\tcorteuwenomdenuiantuanrunen\n8924:A.L10\t8924\tA\tA.L10\t39\tNULL_F NULL_E NULL_LBRH NULL_BOXV TBLR_0 TLR_1 TLR_0 TBLR_0 TL_2 TBLR_0 TRB_1 NULL_LBRH NULL_TLRH NULL_B NULL_E TL_1 TLB_1 TBLR_0 TLR_1 TL_1 TBLR_0 NULL_M NULL_E NULL_LBRH NULL_TLBV TL_2 TBLR_0 TLR_0 TBLR_1 TBLR_0 TLR_1 TRB_1 TLB_2 LB_1 TBLR_0 TLR_1 NULL_TLBV NULL_TLRH NULL_B\tendeterklenketedoenrumen\n8924:B.L11\t8924\tB\tB.L11\t21\tNULL_TLBV NULL_BOXV NULL_F NULL_REV_F TBLR_1 LBR_0 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 NULL_LBRH NULL_F NULL_M NULL_REV_E TLR_0 TBLR_0 TLR_1\tofdieuiantden\n8924:B.L12\t8924\tB\tB.L12\t41\tLB_2 TBLR_0 LB_0 TRB_0 TLB_0 TBLR_2 NULL_BOXH NULL_LBRH NULL_TLBV NULL_F BR_1 LB_0 TRB_0 TBLR_1 TLR_1 TBLR_0 TLB_0 TBLR_0 LB_0 TL_1 NULL_TLBV NULL_TLRH NULL_F NULL_TRBV NULL_REV_F TL_0 TLB_1 BR_1 TBLR_0 TR_0 TBLR_0 LB_1 TL_0 TBLR_0 LB_0 TL_1 TL_2 NULL_E NULL_M NULL_TLBV NULL_TLRH\twechbyschonebeckalsegemaeckt\n8924:B.L13\t8924\tB\tB.L13\t37\tNULL_M NULL_SHIN NULL_BOXV TRB_0 TBLR_0 LBR_0 TL_2 TBLR_0 LB_1 TLR_0 TL_0 TBLR_0 TRB_1 NULL_M NULL_TLBV NULL_SHIN NULL_TLBV TBLR_1 TLB_2 TBLR_0 TRB_1 NULL_BOXV NULL_B NULL_Q NULL_TLBV TL_2 TBLR_0 TL_1 TBLR_1 TLR_1 TLR_1 TBLR_0 TLR_1 NULL_LBRH NULL_TRBV NULL_BOXH NULL_Q\theftemdaerouertekonnen\n8924:B.L14\t8924\tB\tB.L14\t37\tLB_1 TL_0 TRB_1 LB_0 TRB_0 TBLR_0 TRB_1 TBLR_0 TLR_1 NULL_F NULL_M NULL_LBRH NULL_SHIN TBLR_0 TLR_1 TLR_0 TBLR_0 TLR_0 TL_0 TBLR_0 TRB_1 TLR_0 TBLR_0 TLB_2 TRB_1 NULL_M NULL_TRBV NULL_TLRH NULL_Q TBLR_1 TLR_1 BR_1 TBLR_0 TLR_1 BR_0 LB_0 TRB_1\tmarcherenendedaerdeuronsenicr\n8924:B.L15\t8924\tB\tB.L15\t38\tNULL_TLRH NULL_LBRH NULL_BOXV NULL_Q TLB_0 TBLR_0 TLB_1 TBLR_0 TL_2 BR_1 TBLR_1 TLB_1 TLR_0 TBLR_0 NULL_B NULL_BOXV NULL_REV_E NULL_TLRH LB_0 TBLR_1 TLR_1 TLR_1 TBLR_0 TLR_1 TR_0 TBLR_0 BR_1 LB_0 [STRUCK] TRB_0 BR_0 TBLR_0 TLR_0 TBLR_0 TLR_1 NULL_E NULL_TLRH NULL_M\tbeletsoldeconnengesc[STRUCK]hieden\n8924:C.L16\t8924\tC\tC.L16\t34\tNULL_M NULL_BOXV NULL_TRBV NULL_B TBLR_1 LBR_0 TL_2 TBLR_0 TRB_0 TBLR_2 BR_1 BR_0 LB_0 TRB_0 TBLR_1 TBLR_0 LB_0 TL_1 NULL_F NULL_M NULL_B NULL_M NULL_BOXV TLB_0 TBLR_2 BR_1 LB_0 TRB_0 TBLR_1 TLR_1 TBLR_0 TLB_0 TBLR_0 LB_0\toftehysichoeckbyschonebec\n8924:C.L17\t8924\tC\tC.L17\t40\tNULL_TRBV NULL_TLRH NULL_BOXV NULL_Q NULL_REV_F TLB_2 TBLR_0 TRB_1 BR_1 TL_2 TBLR_0 TRB_1 LB_0 TL_1 TL_2 TRB_0 TBLR_0 LBR_0 TL_2 NULL_E NULL_TLRH NULL_LBRH NULL_F NULL_M BR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 TLR_0 TBLR_0 TBLR_1 TLR_1 BR_1 NULL_F NULL_M NULL_B\tuerstercktheftschickendeons\n8924:C.L18\t8924\tC\tC.L18\t37\tNULL_SHIN NULL_TRBV TL_2 TBLR_0 TR_0 TBLR_0 TLR_1 TLR_0 BR_0 TBLR_0 TL_2 TBLR_2 TL_2 NULL_M NULL_E NULL_E NULL_Q TBLR_0 TLR_1 BR_0 TR_0 TBLR_0 LB_0 TBLR_1 TLR_1 TLR_0 BR_0 TR_0 TBLR_0 TLR_1 NULL_TLBV NULL_LBRH NULL_TLRH NULL_F NULL_M NULL_B NULL_M\ttegendietytenigecondigen\n8924:C.L19\t8924\tC\tC.L19\t37\tTLB_1 TLB_2 BR_0 TLR_0 TBLR_0 TLR_1 TL_2 TBLR_0 NULL_LBRH NULL_TLBV NULL_TLBV NULL_BOXH TR_0 TBLR_0 LB_1 TBLR_1 TBLR_0 TL_2 TLR_0 BR_0 TBLR_0 NULL_M NULL_Q NULL_B NULL_M NULL_B NULL_M TBLR_1 TLR_1 BR_1 NULL_M NULL_TLRH LB_1 TBLR_0 TL_2 NULL_TLRH NULL_F\tluidentegemoetdieonsmet\n8924:C.L20\t8924\tC\tC.L20\t38\tTRB_0 TBLR_0 TL_2 LB_0 TBLR_1 TLR_1 TLB_2 TBLR_1 TBLR_2 TLB_2 TBLR_0 TRB_1 TLB_0 TBLR_2 NULL_M NULL_B NULL_TRBV NULL_TLRH BR_1 TL_2 TBLR_0 BR_0 TLR_1 LB_2 TBLR_2 LB_0 TL_1 BR_1 NULL_F NULL_TLRH NULL_BOXV LB_1 TBLR_1 TLR_0 TBLR_0 TRB_1 BR_1 NULL_TLRH\thetconuoyuerbysteinwycksmoders\n8924:C.L21\t8924\tC\tC.L21\t30\tNULL_M NULL_Q NULL_BOXV TRB_0 TLB_2 BR_0 BR_1 NULL_TLRH NULL_BOXV NULL_F NULL_REV_E NULL_M TLR_0 TBLR_0 TLB_2 TRB_1 TLB_0 TRB_1 TBLR_0 TLR_1 TR_0 TBLR_0 TLR_1 NULL_B NULL_M NULL_TLBV NULL_LBRH NULL_M NULL_TLBV NULL_REV_F\thuisdeurbrengen\n8925:A.L01\t8925\tA\tA.L01\t16\tNULL_M NULL_E NULL_LBRH TL_0 TLB_1 BR_1 TBLR_1 LB_2 TBLR_2 TLB_2 TL_0 TLR_1 NULL_F NULL_TLRH NULL_F NULL_B\talsowyuan\n8925:A.L02\t8925\tA\tA.L02\t46\tLB_1 TBLR_0 TLR_1 BR_0 TLR_1 TR_0 TBLR_0 BR_1 TBLR_2 TLR_1 BR_1 TBLR_1 TRB_0 TL_0 TBLR_0 BR_1 TL_2 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 TBLR_1 TLB_2 TBLR_0 TRB_1 TRB_1 TBLR_2 TLR_1 LB_0 TBLR_1 LB_1 TL_2 TBLR_0 TLR_1 BR_0 LB_0 TRB_0 TLB_2 TBLR_1 TLB_1 LB_0 TL_1\tmeningesynsohaestdieuiantouerryncomtenichuolck\n8925:A.L03\t8925\tA\tA.L03\t45\tTLR_0 TBLR_0 TRB_1 LB_2 TBLR_0 TRB_1 BR_1 TL_2 TBLR_0 BR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 TL_2 TBLR_1 TL_2 TLB_2 TBLR_1 TLB_1 TLB_1 TBLR_0 TLR_1 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 TBLR_0 TLR_0 TBLR_0 LBR_0 TBLR_0 TLR_1 LB_0 BR_0 TBLR_0 TLR_0 TBLR_0 BR_1 NULL_M NULL_TLBV\tderwersteschickentotuollencomenedefenciedes\n8925:A.L04\t8925\tA\tA.L04\t45\tTRB_0 TLB_2 BR_0 BR_1 TBLR_0 BR_1 BR_1 TBLR_1 BR_1 TLB_2 TLB_1 TL_2 TR_0 TBLR_2 TBLR_0 TLR_0 BR_0 TR_0 TBLR_0 TLB_2 TL_0 TLR_1 TLR_0 TBLR_0 TR_0 TBLR_0 TL_2 TRB_1 TBLR_1 TLB_2 BR_1 TL_2 TBLR_0 TBLR_0 TLR_1 TLR_0 TBLR_0 TLB_0 TBLR_0 TL_1 TL_0 TLR_1 BR_1 TL_2 TBLR_0\thuisessosultgyedigeuandegetrousteendebekanste\n8925:A.L05\t8925\tA\tA.L05\t46\tBR_1 TBLR_1 TLB_1 TLR_0 TL_0 TL_2 TBLR_0 TLR_1 TLR_0 TBLR_0 TLR_1 TLR_0 BR_0 TBLR_0 LB_2 TBLR_0 TR_0 TBLR_0 TLR_1 TBLR_1 TLB_2 TBLR_0 TRB_1 TLR_0 BR_0 TBLR_0 LB_1 TBLR_1 TRB_1 TL_0 BR_1 BR_1 TBLR_0 TLR_1 TL_1 TBLR_1 TLR_1 TLR_0 BR_0 LB_0 TRB_0 BR_1 TBLR_2 TLR_1 BR_1 TBLR_1\tsoldatendendiewegenouerdiemorassenkondichsynso\n8925:A.L06\t8925\tA\tA.L06\t45\tTBLR_1 LBR_1 TLR_0 BR_0 TBLR_0 TL_2 LB_2 TBLR_0 TLR_1 TL_2 TBLR_0 TL_0 TLB_1 BR_1 TLR_0 BR_0 TBLR_0 TLR_0 TRB_1 TBLR_0 TLR_1 TL_2 TBLR_0 TRB_0 TL_0 TRB_1 LB_2 TL_0 TRB_1 TL_2 BR_1 TL_2 TBLR_1 TL_2 TBLR_1 TLR_1 BR_1 TLR_0 TL_0 TL_2 TBLR_0 TLB_1 BR_0 LB_0 TL_1\topdietwentealsdiedrenteharwartstotonsdatelick\n8925:A.L07\t8925\tA\tA.L07\t44\tBR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 TLR_0 BR_0 TBLR_0 TRB_0 TBLR_0 TL_2 BR_1 TBLR_0 TLB_1 TBLR_1 TBLR_0 TLB_2 TBLR_1 TLB_1 LB_0 TL_1 TBLR_1 LBR_1 TL_2 BR_1 TBLR_0 TL_1 TBLR_0 TRB_1 BR_1 TL_2 TBLR_0 LB_1 TBLR_1 TR_0 TBLR_0 TLR_1 TR_0 TBLR_0 TLB_1 TBLR_0\tschickendiehetseloeuolckoptsekerstemogengele\n8925:A.L08\t8925\tA\tA.L08\t8\tBR_0 TLR_0 TBLR_0 TLR_1 NULL_TLRH NULL_M NULL_SHIN NULL_TLBV\tiden\n8925:B.L08B\t8925\tB\tB.L08B\t2\tNULL_TLRH NULL_F\t-\n8925:B.L09\t8925\tB\tB.L09\t30\tTBLR_1 LB_1 BR_1 TLB_2 TLB_1 TLR_2 TL_0 TLR_1 TLB_0 TBLR_0 BR_1 TL_2 TBLR_0 TLR_1 TL_2 TBLR_0 TLB_0 TBLR_0 TLB_1 TBLR_0 BR_0 TLR_0 TBLR_0 TLR_1 NULL_SHIN NULL_M NULL_F NULL_TLBV NULL_TLRH NULL_P\tomsulxanbestentebeleiden\n8925:C.PS01\t8925\tC\tC.PS01\t13\tTL_1 TLR_1 TR_0 TL_0 TBLR_0 TLR_1 TLR_0 TBLR_0 TBLR_0 TBLR_0 TLR_1 NULL_E NULL_F\tkngaendeeen\n8925:C.PS02\t8925\tC\tC.PS02\t23\tLBR_1 TLB_2 TL_2 TLB_0 TBLR_2 TLR_0 TBLR_0 LBR_1 TBLR_1 TBLR_0 TRB_1 TL_2 TBLR_0 TL_2 TBLR_0 LB_1 TL_0 TL_1 TBLR_0 TLR_1 NULL_M NULL_F NULL_TLRH\tputbydepoertetemaken\n8925:D.PS03\t8925\tD\tD.PS03\t31\tBR_1 TBLR_1 TRB_0 TL_0 TBLR_0 BR_1 TL_2 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 TBLR_1 TLB_2 TBLR_0 TRB_1 TRB_1 TBLR_2 TLR_1 LB_0 TBLR_1 LB_1 TL_2 NULL_M NULL_LBRH NULL_E NULL_LBRH NULL_TLRH\tsohaestdieuiantouerryncomt\n8926:A.L01\t8926\tA\tA.L01\t14\tNULL_TLRH NULL_F LB_2 TBLR_2 BR_1 TBLR_2 TLR_1 TLB_2 TL_0 TLR_1 NULL_TLRH NULL_B NULL_M NULL_F\twysynuan\n8926:A.L02\t8926\tA\tA.L02\t46\tLB_1 TBLR_0 TLR_1 BR_0 TLR_1 TR_0 TBLR_0 NULL_SHIN NULL_B TLR_0 TBLR_0 TLR_1 TLB_2 BR_0 TBLR_0 TRB_1 TLR_0 TBLR_0 TLR_1 NULL_REV_E NULL_F TRB_0 BR_0 TBLR_0 TRB_1 TBLR_1 LBR_1 TL_2 TBLR_0 BR_1 TBLR_2 TLR_1 NULL_REV_E NULL_TLRH NULL_B TBLR_1 LB_1 TLR_0 TBLR_0 TLR_1 NULL_M TLR_1 TBLR_0 TR_0 TBLR_0 TLR_1\tmeningedenuierdenhieroptesynomdennegen\n8926:A.L03\t8926\tA\tA.L03\t46\tTLR_0 TBLR_0 TLR_1 TLR_0 TBLR_0 BR_1 TBLR_0 BR_1 NULL_F NULL_SHIN TL_2 TBLR_1 TL_2 BR_1 LB_2 TBLR_1 TLB_1 NULL_LBRH NULL_TLBV TL_0 TLR_1 TL_2 TBLR_0 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 NULL_TLBV NULL_E NULL_M LB_2 TL_0 TBLR_0 TRB_1 TL_2 TBLR_0 TR_0 TBLR_0 TLR_1 NULL_BOXV NULL_F NULL_TLRH TR_0 TBLR_2 NULL_E\tdendesestotswolantecomenwaertegengy\n8926:A.L04\t8926\tA\tA.L04\t47\tTLR_1 BR_0 TBLR_0 TL_2 BR_1 TLB_2 TLB_1 TL_2 NULL_REV_F NULL_SHIN NULL_E TLB_1 TL_0 TL_2 TBLR_0 TLR_1 NULL_E NULL_B TLR_0 BR_0 TBLR_0 NULL_E NULL_E BR_0 TLR_0 TBLR_0 TLR_1 LB_2 TL_2 TLR_0 BR_0 TBLR_0 NULL_TLRH NULL_BOXV TR_0 TRB_1 TL_0 TBLR_0 LBR_0 BR_1 LB_0 TRB_0 TL_0 LBR_1 NULL_E NULL_SLASHBOX NULL_F\tnietsultlatendieidenwtdiegraefschap\n8926:A.L05\t8926\tA\tA.L05\t47\tTLB_0 TBLR_0 TLR_1 TL_2 TBLR_0 LB_1 NULL_F NULL_LBRH TLB_0 TBLR_2 TLB_2 NULL_TLRH NULL_REV_F TL_2 TBLR_0 TLB_0 TBLR_0 BR_1 LB_0 TRB_0 TBLR_0 BR_0 TLR_0 TBLR_0 TLR_1 NULL_SHIN NULL_M TLR_0 BR_0 TBLR_0 TBLR_1 TLR_1 BR_1 NULL_TLBV NULL_BOXV TLR_0 BR_0 TBLR_0 TL_0 TLR_1 LB_2 TBLR_2 BR_1 BR_0 TLR_1 TR_0 TBLR_0\tbentembyutebescheidendieonsdieanwysinge\n8926:A.L06\t8926\tA\tA.L06\t34\tNULL_REV_E NULL_F NULL_SHIN TLB_2 TL_0 TLR_1 TLR_0 TBLR_0 LB_2 TBLR_0 LB_0 TRB_0 NULL_LBRH NULL_M TBLR_1 LBR_1 TLB_1 BR_0 TLR_1 TR_0 TBLR_0 TLR_1 TLR_0 TBLR_1 TBLR_0 TLR_1 LB_1 TBLR_1 TR_0 TBLR_0 TLR_1 NULL_TLBV NULL_F NULL_BOXV\tuandewechoplingendoenmogen\n8926:B.L07B\t8926\tB\tB.L07B\t18\tNULL_E NULL_E NULL_TLBV NULL_SHIN TBLR_1 LBR_1 BR_1 LB_2 TBLR_1 TLB_1 NULL_M NULL_B NULL_REV_F TLB_1 TL_0 TL_2 TBLR_0 TLR_1\topswollaten\n8926:B.L08\t8926\tB\tB.L08\t8\tLB_2 TBLR_0 TL_2 TBLR_0 TLR_1 NULL_LBRH NULL_E NULL_TRBV\tweten\n8926:C.L08B\t8926\tC\tC.L08B\t32\tNULL_REV_E TBLR_1 BR_0 LB_0 TL_1 TLB_0 TBLR_0 BR_1 TLB_1 TBLR_0 TLB_1 TL_2 NULL_F NULL_REV_E NULL_TRBV TLR_0 BR_0 TLB_2 TBLR_0 TRB_1 BR_1 TBLR_0 LBR_1 TBLR_0 TRB_1 BR_1 TBLR_1 TLR_1 TBLR_0 TLR_1 NULL_F NULL_M\toickbesleltdiuersepersonen\n8926:C.L09\t8926\tC\tC.L09\t46\tTLR_0 BR_0 TBLR_0 TBLR_1 TLR_1 BR_1 TL_0 TLB_1 TLB_1 TBLR_0 NULL_BOXV NULL_REV_E NULL_LBRH LB_0 TBLR_1 TLR_1 TL_2 BR_1 LB_0 TRB_0 TL_0 LBR_1 NULL_M NULL_TLBV LB_2 TL_2 TRB_0 TBLR_0 TL_2 TBLR_1 TLB_1 TLR_0 TL_0 LB_1 TL_2 NULL_F NULL_LBRH NULL_F TLR_1 TL_0 LB_0 TBLR_1 TLB_2 TBLR_1 TBLR_1 TRB_1\tdieonsallecontschapwthetoldamtnacouoor\n8926:C.L10\t8926\tC\tC.L10\t33\tTLR_0 TBLR_0 TLR_1 NULL_REV_F NULL_SLASHBOX NULL_M NULL_B TBLR_0 TLR_1 TLR_0 TBLR_0 TL_0 TLR_1 TLB_2 NULL_E NULL_TLBV BR_1 TLB_2 TLB_1 TLB_1 TBLR_0 TLR_1 TLB_0 TRB_1 TBLR_0 TLR_1 TR_0 TBLR_0 TLR_1 NULL_SHIN NULL_BOXH NULL_TLBV NULL_F\tdenendeanusullenbrengen\n8926:D.L11B\t8926\tD\tD.L11B\t1\tNULL_M\t-\n8926:D.L12\t8926\tD\tD.L12\t44\tNULL_REV_E NULL_E NULL_LBRH TLR_0 TL_0 TL_2 TBLR_0 TLB_1 BR_0 LB_0 TRB_0 NULL_E NULL_F NULL_TRBV TBLR_1 LBR_1 NULL_TLBV NULL_SHIN BR_1 LB_2 TBLR_1 TLB_1 NULL_BOXV NULL_SHIN TL_2 TBLR_0 TR_0 TBLR_0 LB_1 TBLR_1 TL_2 TBLR_0 NULL_TLBV NULL_BOXV BR_1 LB_0 TRB_0 BR_0 LB_0 TL_1 TBLR_0 TLR_1 NULL_TRBV NULL_TLRH\tdatelichopswoltegemoteschicken\n8926:E.L13\t8926\tE\tE.L13\t32\tNULL_M NULL_B BR_1 TBLR_1 TLR_0 BR_0 TBLR_0 TLB_2 BR_0 TL_0 TLR_1 TL_2 NULL_M NULL_B LB_1 TBLR_0 TL_2 TBLR_0 TLR_1 BR_0 TR_0 TBLR_0 NULL_LBRH NULL_F NULL_REV_E TRB_1 TLB_2 TL_2 TBLR_0 TRB_1 BR_0 TBLR_0\tsodieuiantmetenigeruterie\n8926:E.L14\t8926\tE\tE.L14\t46\tNULL_M NULL_F TBLR_1 TLB_2 TBLR_0 TRB_1 TRB_0 TBLR_0 TL_2 NULL_F NULL_LBRH NULL_TLRH LB_1 TBLR_1 TBLR_0 TRB_1 LBR_1 TL_0 BR_1 BR_1 TBLR_0 TBLR_0 TRB_1 TLR_0 TBLR_0 NULL_TLBV NULL_F TRB_0 TBLR_1 TLB_1 TL_2 TL_2 LB_2 TBLR_0 NULL_SLASHBOX NULL_M NULL_E TL_0 TLR_1 TLR_0 BR_0 TBLR_0 NULL_F NULL_B NULL_E NULL_LBRH\touerhetmoerpasseerdeholttweandie\n8926:E.L15\t8926\tE\tE.L15\t47\tTLB_0 TBLR_0 BR_1 TL_2 TBLR_0 BR_1 TL_2 TLB_2 LB_0 TL_1 TBLR_0 TLR_1 NULL_REV_F NULL_TLRH NULL_BOXV TR_0 TBLR_0 BR_1 LB_0 TRB_0 TLB_2 TL_2 BR_1 NULL_M NULL_F TL_2 TBLR_0 TR_0 TBLR_0 TLR_1 NULL_SHIN NULL_TLRH TBLR_1 TLR_1 BR_1 TBLR_0 TL_0 TLR_1 LB_0 TBLR_1 LB_1 BR_1 TL_2 TBLR_0 NULL_F NULL_TLBV NULL_REV_E\tbestestuckengeschutstegenonseancomste\n8926:E.L16\t8926\tE\tE.L16\t12\tTR_0 TBLR_0 TRB_1 TBLR_0 TBLR_0 TL_2 NULL_M NULL_TLBV NULL_B NULL_REV_F NULL_REV_E NULL_F\tgereet\n8928:A.L03\t8928\tA\tA.L03\t8\tNULL_TLRH NULL_B NULL_LBRH TLR_0 TBLR_0 LB_2 TBLR_2 TLB_1\tdewyl\n8928:A.L04\t8928\tA\tA.L04\t45\tNULL_SHIN NULL_E LB_2 TBLR_2 TR_0 TBLR_0 TLR_0 TBLR_0 TLR_1 TL_1 TBLR_0 TLR_1 NULL_F NULL_TLRH LB_1 TBLR_0 TL_2 TRB_0 TBLR_0 TL_2 NULL_M TLB_1 TBLR_0 TR_0 TBLR_0 TRB_1 TLR_0 TBLR_0 TRB_1 LB_2 TBLR_0 TRB_1 TL_2 BR_1 TL_2 TBLR_0 LB_0 TBLR_1 LB_1 TBLR_0 TLR_1 NULL_B NULL_SHIN NULL_TLBV NULL_F\twygedenkenmethetlegerderwertstecomen\n8928:B.L05\t8928\tB\tB.L05\t22\tNULL_SHIN NULL_F NULL_LBRH TBLR_1 LBR_0 LB_2 TBLR_2 TLR_0 TL_0 TBLR_0 TRB_1 LB_1 TBLR_0 TL_2 TLR_0 TBLR_0 TLR_1 TLB_1 TBLR_0 TR_0 TBLR_0 TRB_1\tofwydaermetdenleger\n8928:B.L06\t8928\tB\tB.L06\t47\tTLR_0 TBLR_0 BR_1 TLB_2 BR_0 TL_0 TLR_1 TL_2 BR_1 TLR_0 TBLR_0 TLB_2 TRB_1 TL_2 TBLR_1 LB_0 TRB_0 TL_2 TLR_1 TL_0 NOM_GRONINGEN NULL_TLRH NULL_E TBLR_1 TBLR_0 LB_0 TL_1 BR_1 TLB_2 TLB_1 TLB_1 TBLR_0 TLR_1 TLB_0 TBLR_0 TLB_1 TBLR_0 TL_2 TL_2 TBLR_0 TLR_1 LB_0 TBLR_1 TLR_1 TLR_1 TBLR_0 TLR_1\tdesuiantsdeurtochtna{Groningen}oecksullenbelettenconnen\n8928:B.L07\t8928\tB\tB.L07\t7\tNULL_F NULL_TLBV NULL_B NULL_TLRH NULL_D NULL_F NULL_M\t-\n'
EMBEDDED_DIFF_AUDIT_TSV = "audit_id\tcatalogue\tcoordinate\tchange_type\tupstream_token\taudited_token\tupstream_reading\taaymeloglu_reading\tsummary\tbare_ink_evidence\n8924:A.L05.21\t8924\tA.L05.21\ttoken_delete\tTBLR_0\t(deleted)\tpeerden\tperden\tpeerden -> perden\t6x bare ink shows only one empty square (TBLR_0=e) between p (LBR_1) and r (TRB_1); valid 16c Dutch 'perden'\n8924:A.L07.4-11\t8924\tA.L07.4-11\thole_resolved\tTR_0..TBLR_0\tunchanged\t[gnogsame?]\tgnogsame\tgnogsame confirmed firm\t6x bare ink confirms all 8 signs sharp; attested 16c eastern Dutch syncope for genoegsame\n8924:A.L08.24\t8924\tA.L08.24\ttoken_edit\t[BLOT]\tNULL_TLRH\t[...]\tN_A (null)\t[BLOT] -> NULL_TLRH\t10x bare ink shows intact crossbarred cap (NULL_TLRH) directly above light tan stain; identical to A.L08.23\n8924:A.L08.25-A.L09.9\t8924\tA.L08.25-A.L09.9\thole_resolved\tTL_2..TLR_1\tunchanged\t[twe?] [halue?] [corteuwen?]\ttwe halue corteuwen\ttwe halue corteuwen confirmed firm\t6x-10x bare ink confirms all signs crisp once A.L08.24 is resolved as NULL_TLRH; standard 16c artillery term\n8924:A.L09.25\t8924\tA.L09.25\ttoken_edit\t[BLOT]\tNULL_F\t[...]\tN_F (null)\t[BLOT] -> NULL_F\t10x bare ink shows complete F-shaped null (NULL_F) through translucent stain; eliminates second phantom blot hole\n8924:A.L09.29-A.L10.21\t8924\tA.L09.29-A.L10.21\thole_resolved\tTLB_2..TBLR_0\tunchanged\t[uan?] [runen?] [ende?] [ter?] [klenke?]\tuan runen ende ter klenke\tuan runen ende ter klenke confirmed firm\t6x-10x bare ink confirms all signs crisp once A.L09.25 is resolved as NULL_F; Drenthe sites Ruinen and Ter Klencke\n8924:A.L09.37\t8924\tA.L09.37\ttoken_edit\tNULL_Q?\tNULL_Q\tNULL_Q?\tN_Q (null)\tNULL_Q? -> NULL_Q\t8x bare ink confirms right-descender null (NULL_Q) cleanly at right margin\n8924:B.L11.14\t8924\tB.L11.14\ttoken_edit\tTLR_0\tTL_2\tuiand\tuiant\tuiand -> uiant\t6x bare ink shows TL_2 (top-left corner with two vertical dots, no right leg); valid 16c Dutch 'uiant'\n8924:B.L12.29\t8924\tB.L12.29\ttoken_edit\tTBLR_1\tTBLR_0\talso\t?alse\talso -> alse (clerk slip)\t6x bare ink shows empty square (TBLR_0=e, zero interior dot); 1-dot clerk slip for 'also', excluded from firm count\n8924:B.L13.28-33\t8924\tB.L13.28-33\tdispute_confirmed\tTL_1 TBLR_1..\tunchanged\tkonnen\t^konnen\tkonnen confirmed firm\t6x bare ink shows single central dot in TBLR_1 (o), no second dot\n8924:B.L13.8\t8924\tB.L13.8\ttoken_edit\tTBLR_1\tTBLR_0\tom\t?em\tom -> em (clerk slip)\t6x bare ink shows empty square (TBLR_0=e, zero interior dot); 1-dot clerk slip for 'om', excluded from firm count\n8924:B.L14.37\t8924\tB.L14.37\ttoken_edit\tTRB_0\tTRB_1\tenich\t?enicr\tenich -> enicr (clerk slip)\t6x bare ink shows single interior dot inside right bracket (TRB_1=r); 1-dot clerk slip for 'enich', excluded from firm count\n8924:B.L15.12\t8924\tB.L15.12\ttoken_edit\tTLB_2\tTLB_1\tsoude\tsolde\tsoude -> solde\t6x bare ink shows single central dot inside left bracket (TLB_1=l); valid 16c eastern Dutch 'solde'\n8924:B.L15.28-29\t8924\tB.L15.28-29\ttoken_insert\t(absent)\t[STRUCK]\tgeschieden\t?gesc_hieden\tgeschieden -> gesc[STRUCK]hieden\t8x bare ink shows intact LB_0 (c) and TRB_0 (h) separated by a heavy vertical cancellation stroke; conservatively excluded from strict unmodified count\n8924:C.L17.13-14\t8924\tC.L17.13-14\ttoken_insert\t(absent)\tTL_1\tuersterct\tuersterckt\tuersterct -> uersterckt\t8x bare ink shows unmistakable TL_1 (top-left corner with bold central dot=k) between c and t; valid 16c Dutch 'uersterckt'\n8924:C.L18.11-13\t8924\tC.L18.11-13\tdispute_confirmed\tTL_2 TBLR_2 TL_2\tunchanged\ttyt\t^tyt\ttyt confirmed firm\t6x bare ink shows two crisp vertical dots inside TBLR_2 (y)\n8924:C.L19.1\t8924\tC.L19.1\ttoken_edit\tTR_0\tTLB_1\tguiden\tluiden\tguiden -> luiden\t8x bare ink shows three-wall left bracket with single central dot (TLB_1=l); valid 16c Dutch 'condigen luiden'\n8924:C.L20.32-37\t8924\tC.L20.32-37\thole_resolved\tLB_1..BR_1\tunchanged\t[moders?]\tmoders\tmoders confirmed firm\t8x bare ink confirms all 6 signs sharp; plain 16c Dutch noun 'moders' (Steenwycks huis is on KHA 075)\n8925:A.L03.1-7\t8925\tA.L03.1-7\thole_resolved\tTLR_0..BR_1\tunchanged\t[derwers?]\tderwers\tderwers confirmed firm\t6x bare ink confirms all 7 signs crisp; attested verbatim in 16c Dutch (BMHG 'derwers te trecken')\n8925:A.L04.16\t8925\tA.L04.16\ttoken_edit\tTLR_1\tTLR_0\tenige\t?edige\tenige -> edige (clerk slip)\t6x bare ink shows empty cap (TLR_0=d, zero dot vs bold dot in uan four signs right); clerk slip for 'enige', excluded from firm count\n8925:A.L05.9-11\t8925\tA.L05.9-11\thole_resolved\tTLR_0 TBLR_0 TLR_1\tunchanged\t[den?]\tden\tden confirmed firm\t6x bare ink confirms all 3 signs crisp; standard 16c Dutch dative plural relative pronoun\n8925:A.L07.18\t8925\tA.L07.18\ttoken_edit\tTLB_2\tTBLR_1\tselue\t?seloe\tselue -> seloe (clerk slip)\t6x bare ink shows closed four-wall square with one central dot (TBLR_1=o); clerk slip for 'selue', excluded from firm count\n8925:A.L07.27\t8925\tA.L07.27\ttoken_edit\tTL_2?\tTL_2\t[opt?]\topt\topt? -> opt (resolved)\t6x bare ink shows two crisp vertical dots inside top-left corner (TL_2=t); resolves upstream hole 'opt'\n8925:B.L09.7-14\t8925\tB.L09.7-14\thole_resolved\tTL_0..TLR_1\tunchanged\t[an?] [besten?]\tan besten\tan besten confirmed firm\t5x bare ink confirms all 8 signs crisp; attested verbatim in Egbert Alting's Groningen diary\n8925:C.PS01.1\t8925\tC.PS01.1\ttoken_edit\tTL_0\tTL_1\tangaende\t?kngaende\tangaende -> kngaende (clerk slip)\t8x bare ink shows bold iron-gall dot inside top-left corner (TL_1=k vs empty TL_0 three signs right); clerk slip for 'angaende', excluded from firm count\n8925:D.PS03.14\t8925\tD.PS03.14\ttoken_delete\tTLR_0\t(deleted)\tuiandt\t^uiant\tuiandt -> uiant\t8x bare ink shows only one sign (TL_2=t, light tan smudge on right) after TLR_1 (n), no d before t; valid 16c Dutch 'uiant' matching A.L02\n8925:D.PS03.8-9\t8925\tD.PS03.8-9\ttoken_insert\t(absent)\tBR_0\tde\tdie\tde -> die\t8x bare ink shows unmistakable BR_0 (i) between TLR_0 (d) and TBLR_0 (e); restores 'die'\n8926:A.L01.5-7\t8926\tA.L01.5-7\tdispute_confirmed\tBR_1 TBLR_2 TLR_1\tunchanged\tsyn\t^syn\tsyn confirmed firm\t6x bare ink shows single interior dot in BR_1 (s) plus stray speck outside above corner; key 26 has no BR_2\n8926:A.L02.26-27\t8926\tA.L02.26-27\thole_resolved\tTBLR_1 LBR_1\tunchanged\t[op?]\top\top confirmed firm\t6x bare ink confirms TBLR_1 LBR_1 sharp; standard 16c Dutch 'hier op te syn' (to set out from here)\n8926:A.L02.30-32\t8926\tA.L02.30-32\tdispute_confirmed\tBR_1 TBLR_2 TLR_1\tunchanged\tsyn\t^syn\tsyn confirmed firm\t6x bare ink shows clean BR_1 (s), TBLR_2 (y), TLR_1 (n) with no crossbar\n8926:A.L03.23\t8926\tA.L03.23\ttoken_edit\tTBLR_1\tTBLR_0\tto\tte\tto -> te\t6x bare ink shows empty square (TBLR_0=e); valid 16c Dutch 'an te comen'\n8926:A.L04.19-27\t8926\tA.L04.19-27\tpartial_resolve\tTLR_0..TLR_1\tunchanged\t[die?] [iden?]\tdie ?iden\tdie firm; iden kept excluded (clerk slip)\t10x bare ink shows crisp 'die', two solid-bar NULL_E signs, then 'iden'; clerk confused l/u with NULL_E -> iden stays excluded\n8926:A.L04.44\t8926\tA.L04.44\ttoken_edit\tLBR_0\tLBR_1\tgraefschaf\tgraefschap\tgraefschaf -> graefschap\t8x bare ink shows bold central dot inside cup (LBR_1=p vs empty LBR_0=f earlier in same word); valid 16c Dutch 'graefschap'\n8926:A.L05.11\t8926\tA.L05.11\ttoken_edit\tNULL_E\tTLB_2\t(omitted as NULL_E)\tu\tNULL_E -> u (recovered word)\t6x bare ink shows two horizontal dots inside left bracket (TLB_2=u, no middle bar); restores grammatical 'by u te bescheiden' (+1 firm word)\n8926:A.L05.5\t8926\tA.L05.5\ttoken_edit\tTBLR_1\tTBLR_0\tbentom\tbentem\tbentom -> bentem\t6x bare ink shows empty square (TBLR_0=e); valid 16c Dutch 'bentem' (Bentheim)\n8926:A.L05.9-10\t8926\tA.L05.9-10\thole_resolved\tTLB_0 TBLR_2\tunchanged\t[by?]\tby\tby confirmed firm\t6x bare ink confirms 'by' followed by restored 'u' (A.L05.11): grammatical 'by u te bescheiden'\n8926:A.L06.4\t8926\tA.L06.4\ttoken_edit\tNULL_E\tTLB_2\tan\tuan\tan -> uan\t6x bare ink shows two clear interior dots inside left bracket (TLB_2=u, no middle bar); valid 16c Dutch 'uan de wech'\n8926:B.L07B.8\t8926\tB.L07B.8\ttoken_edit\tTLB_2\tLB_2\tsuol\tswol\tsuol -> swol\t6x bare ink shows open-top LB_2 (w, two vertical dots, no top bar); matches 'swol' in A.L03 and D.L12\n8926:C.L08B.23\t8926\tC.L08B.23\ttoken_delete\tNULL_SHIN\t(deleted)\tNULL_SHIN\t(absent)\tphantom NULL_SHIN removed\t6x bare ink shows diuerse followed directly by personen with no intervening NULL_SHIN\n8926:C.L08B.9\t8926\tC.L08B.9\ttoken_edit\tTL_2\tTLB_1\tbestelt\t?beslelt\tbestelt -> beslelt (clerk slip)\t6x bare ink shows heavy bottom bar and single central dot (TLB_1=l, matching pos 11); clerk slip for 'bestelt', excluded from firm count\n8926:C.L09.17\t8926\tC.L09.17\ttoken_edit\tTLR_0\tTL_2\tcondschap\tcontschap\tcondschap -> contschap\t6x bare ink shows TL_2 (two vertical dots, open right); valid 16c Dutch 'contschap'\n8926:C.L09.23-24\t8926\tC.L09.23-24\ttoken_insert\t(absent)\tNULL_TLBV\t(omitted)\tN_TL_V (null)\tinsert second null after NULL_M\t5x bare ink shows a second barred vertical null between NULL_M and LB_2 (wt)\n8926:C.L09.24\t8926\tC.L09.24\ttoken_edit\tTLB_2\tLB_2\tut\twt\tut -> wt\t5x bare ink shows open-top LB_2 (w, two vertical dots); matches 'wt' in A.L04\n8926:C.L09.38-39\t8926\tC.L09.38-39\thole_resolved\tTLR_1 TL_0\tunchanged\t[na?]\tna\tna confirmed firm\t5x bare ink confirms TLR_1 TL_0 crisp ('na couoorden')\n8926:C.L10.12-14\t8926\tC.L10.12-14\thole_resolved\tTL_0 TLR_1 TLB_2\tunchanged\t[an?] [u?]\tan u\tan u confirmed firm\t6x bare ink confirms TL_0 TLR_1 TLB_2 crisp ('ende an u sullen brengen')\n8926:D.L12.11\t8926\tD.L12.11\ttoken_edit\tTL_1\tTRB_0\tdatelick\tdatelich\tdatelick -> datelich\t6x bare ink shows right-hand bracket with zero dots (TRB_0=h); valid 16c eastern Dutch 'datelich'\n8926:E.L14.30\t8926\tE.L14.30\ttoken_edit\tTLB_2\tTLB_1\t[hout?]\tholt\thout? -> holt (resolved)\t5x bare ink shows single central dot inside left bracket (TLB_1=l); valid 16c eastern Dutch imperative 'holt' (cf. holden in 8929)\n8926:E.L14.32-39\t8926\tE.L14.32-39\tpartial_resolve\tTL_2..TLR_1\tunchanged\t[twe?] [an?]\ttwe uan\ttwe firm; E.L14.37=NULL_E so 'an' kept excluded\t10x bare ink shows crisp 'twe' and solid middle bar on E.L14.37 (NULL_E, not TLB_2=u); bare-ink 'an' (for 'uan') stays excluded\n8926:E.L15.22-23\t8926\tE.L15.22-23\ttoken_insert\t(absent)\tBR_1\tgeschut\t?ge_chuts\tgeschut -> geschuts\t10x bare ink shows crisp BR_1 (s) directly after TL_2 (t); restores grammatical genitive 'stucken geschuts' (E.L15.18 is BR_1=s; key 26 has no BR_2)\n8928:A.L04.19\t8928\tA.L04.19\ttoken_edit\tTBLR_0?\tTBLR_0\th[e?]t\thet\th[e?]t -> het (resolved)\t6x bare ink shows crisp four-wall empty square (TBLR_0=e); resolves upstream hole 'het'\n8928:B.L06.21\t8928\tB.L06.21\tnomenclator_confirmed\tNOM_GRONINGEN\tunchanged\t[Groningen?]\tgroningen\tNOM_GRONINGEN confirmed on KHA 075\t5x bare ink shows crisp dotted ring matching KHA A23-311 scan 075 col. 2 line 7 ('Groningen'); counted outside alphabetic-only strict share\n8928:B.L06.3\t8928\tB.L06.3\ttoken_edit\tBR_1?\tBR_1\tde[s?]\tdes\tde[s?] -> des (resolved)\t5x bare ink shows crisp single interior dot inside BR_1 (s); resolves upstream hole 'des'\n8928:B.L06.42-47\t8928\tB.L06.42-47\tdispute_confirmed\tLB_0..TLR_1\tunchanged\tconnen\tconnen (LTR1/TL1)\tconnen confirmed firm\t6x bare ink shows intact right leg on final TLR_1 (n) near right paper edge\n8928:B.L06.8\t8928\tB.L06.8\ttoken_edit\tTL_2?\tTL_2\tuian[t?]s\tuiants\tuian[t?]s -> uiants (resolved)\t5x bare ink shows two crisp vertical dots inside TL_2 (t); resolves upstream hole 'uiants'\n"
EMBEDDED_WORD_STREAMS = {
  "8924": {
    "A": [
      [
        "wy",
        1,
        "firm"
      ],
      [
        "hebben",
        1,
        "firm"
      ],
      [
        "secours",
        1,
        "firm"
      ],
      [
        "uan",
        1,
        "firm"
      ],
      [
        "syn",
        1,
        "firm"
      ],
      [
        "excellentie",
        1,
        "firm"
      ],
      [
        "becomen",
        1,
        "firm"
      ],
      [
        "ende",
        1,
        "firm"
      ],
      [
        "stellen",
        1,
        "firm"
      ],
      [
        "den",
        1,
        "firm"
      ],
      [
        "tueden",
        1,
        "firm"
      ],
      [
        "iuly",
        1,
        "firm"
      ],
      [
        "to",
        1,
        "firm"
      ],
      [
        "meppel",
        1,
        "firm"
      ],
      [
        "to",
        1,
        "firm"
      ],
      [
        "syn",
        1,
        "firm"
      ],
      [
        "met",
        1,
        "firm"
      ],
      [
        "acht",
        1,
        "firm"
      ],
      [
        "compaignien",
        1,
        "firm"
      ],
      [
        "perden",
        1,
        "firm"
      ],
      [
        "ende",
        1,
        "firm"
      ],
      [
        "uyftyn",
        1,
        "firm"
      ],
      [
        "uendels",
        1,
        "firm"
      ],
      [
        "to",
        1,
        "firm"
      ],
      [
        "uoet",
        1,
        "firm"
      ],
      [
        "om",
        1,
        "firm"
      ],
      [
        "het",
        1,
        "firm"
      ],
      [
        "huis",
        1,
        "firm"
      ],
      [
        "met",
        1,
        "firm"
      ],
      [
        "gnogsame",
        1,
        "firm"
      ],
      [
        "noetdruft",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "uersien",
        1,
        "firm"
      ],
      [
        "nemen",
        1,
        "firm"
      ],
      [
        "oeck",
        1,
        "firm"
      ],
      [
        "mede",
        1,
        "firm"
      ],
      [
        "twe",
        1,
        "firm"
      ],
      [
        "halue",
        1,
        "firm"
      ],
      [
        "corteuwen",
        1,
        "firm"
      ],
      [
        "om",
        1,
        "firm"
      ],
      [
        "den",
        1,
        "firm"
      ],
      [
        "uiant",
        1,
        "firm"
      ],
      [
        "uan",
        1,
        "firm"
      ],
      [
        "runen",
        1,
        "firm"
      ],
      [
        "ende",
        1,
        "firm"
      ],
      [
        "ter",
        1,
        "firm"
      ],
      [
        "klenke",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "doen",
        1,
        "firm"
      ],
      [
        "rumen",
        1,
        "firm"
      ]
    ],
    "B": [
      [
        "of",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "uiant",
        1,
        "firm"
      ],
      [
        "den",
        1,
        "firm"
      ],
      [
        "wech",
        1,
        "firm"
      ],
      [
        "by",
        1,
        "firm"
      ],
      [
        "schonebeck",
        1,
        "firm"
      ],
      [
        "alse",
        0,
        "clerk_slip"
      ],
      [
        "gemaeckt",
        1,
        "firm"
      ],
      [
        "heft",
        1,
        "firm"
      ],
      [
        "em",
        0,
        "clerk_slip"
      ],
      [
        "daer",
        1,
        "firm"
      ],
      [
        "ouer",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "konnen",
        1,
        "firm"
      ],
      [
        "marcheren",
        1,
        "firm"
      ],
      [
        "ende",
        1,
        "firm"
      ],
      [
        "daerdeur",
        1,
        "firm"
      ],
      [
        "ons",
        1,
        "firm"
      ],
      [
        "enicr",
        0,
        "clerk_slip"
      ],
      [
        "belet",
        1,
        "firm"
      ],
      [
        "solde",
        1,
        "firm"
      ],
      [
        "connen",
        1,
        "firm"
      ],
      [
        "gesc[STRUCK]hieden",
        0,
        "struck_slip"
      ]
    ],
    "C": [
      [
        "ofte",
        1,
        "firm"
      ],
      [
        "hy",
        1,
        "firm"
      ],
      [
        "sich",
        1,
        "firm"
      ],
      [
        "oeck",
        1,
        "firm"
      ],
      [
        "by",
        1,
        "firm"
      ],
      [
        "schonebec",
        1,
        "firm"
      ],
      [
        "uersterckt",
        1,
        "firm"
      ],
      [
        "heft",
        1,
        "firm"
      ],
      [
        "schickende",
        1,
        "firm"
      ],
      [
        "ons",
        1,
        "firm"
      ],
      [
        "tegen",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "tyt",
        1,
        "firm"
      ],
      [
        "enige",
        1,
        "firm"
      ],
      [
        "condigen",
        1,
        "firm"
      ],
      [
        "luiden",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "gemoet",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "ons",
        1,
        "firm"
      ],
      [
        "met",
        1,
        "firm"
      ],
      [
        "het",
        1,
        "firm"
      ],
      [
        "conuoy",
        1,
        "firm"
      ],
      [
        "uerby",
        1,
        "firm"
      ],
      [
        "steinwycks",
        1,
        "firm"
      ],
      [
        "moders",
        1,
        "firm"
      ],
      [
        "huis",
        1,
        "firm"
      ],
      [
        "deurbrengen",
        1,
        "firm"
      ]
    ]
  },
  "8925": {
    "A": [
      [
        "also",
        1,
        "firm"
      ],
      [
        "wy",
        1,
        "firm"
      ],
      [
        "uan",
        1,
        "firm"
      ],
      [
        "meninge",
        1,
        "firm"
      ],
      [
        "syn",
        1,
        "firm"
      ],
      [
        "so",
        1,
        "firm"
      ],
      [
        "haest",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "uiant",
        1,
        "firm"
      ],
      [
        "ouer",
        1,
        "firm"
      ],
      [
        "ryn",
        1,
        "firm"
      ],
      [
        "comt",
        1,
        "firm"
      ],
      [
        "enich",
        1,
        "firm"
      ],
      [
        "uolck",
        1,
        "firm"
      ],
      [
        "derwers",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "schicken",
        1,
        "firm"
      ],
      [
        "tot",
        1,
        "firm"
      ],
      [
        "uollencomene",
        1,
        "firm"
      ],
      [
        "defencie",
        1,
        "firm"
      ],
      [
        "des",
        1,
        "firm"
      ],
      [
        "huises",
        1,
        "firm"
      ],
      [
        "so",
        1,
        "firm"
      ],
      [
        "sult",
        1,
        "firm"
      ],
      [
        "gy",
        1,
        "firm"
      ],
      [
        "edige",
        0,
        "clerk_slip"
      ],
      [
        "uan",
        1,
        "firm"
      ],
      [
        "de",
        1,
        "firm"
      ],
      [
        "getrouste",
        1,
        "firm"
      ],
      [
        "ende",
        1,
        "firm"
      ],
      [
        "bekanste",
        1,
        "firm"
      ],
      [
        "soldaten",
        1,
        "firm"
      ],
      [
        "den",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "wegen",
        1,
        "firm"
      ],
      [
        "ouer",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "morassen",
        1,
        "firm"
      ],
      [
        "kondich",
        1,
        "firm"
      ],
      [
        "syn",
        1,
        "firm"
      ],
      [
        "so",
        1,
        "firm"
      ],
      [
        "op",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "twente",
        1,
        "firm"
      ],
      [
        "als",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "drente",
        1,
        "firm"
      ],
      [
        "harwarts",
        1,
        "firm"
      ],
      [
        "tot",
        1,
        "firm"
      ],
      [
        "ons",
        1,
        "firm"
      ],
      [
        "datelick",
        1,
        "firm"
      ],
      [
        "schicken",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "het",
        1,
        "firm"
      ],
      [
        "seloe",
        0,
        "clerk_slip"
      ],
      [
        "uolck",
        1,
        "firm"
      ],
      [
        "opt",
        1,
        "firm"
      ],
      [
        "sekerste",
        1,
        "firm"
      ],
      [
        "mogen",
        1,
        "firm"
      ],
      [
        "geleiden",
        1,
        "firm"
      ]
    ],
    "B": [
      [
        "om",
        1,
        "firm"
      ],
      [
        "sulx",
        1,
        "firm"
      ],
      [
        "an",
        1,
        "firm"
      ],
      [
        "besten",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "beleiden",
        1,
        "firm"
      ]
    ],
    "C": [
      [
        "kngaende",
        0,
        "clerk_slip"
      ],
      [
        "een",
        1,
        "firm"
      ],
      [
        "put",
        1,
        "firm"
      ],
      [
        "by",
        1,
        "firm"
      ],
      [
        "de",
        1,
        "firm"
      ],
      [
        "poerte",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "maken",
        1,
        "firm"
      ]
    ],
    "D": [
      [
        "so",
        1,
        "firm"
      ],
      [
        "haest",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "uiant",
        1,
        "firm"
      ],
      [
        "ouer",
        1,
        "firm"
      ],
      [
        "ryn",
        1,
        "firm"
      ],
      [
        "comt",
        1,
        "firm"
      ]
    ]
  },
  "8926": {
    "A": [
      [
        "wy",
        1,
        "firm"
      ],
      [
        "syn",
        1,
        "firm"
      ],
      [
        "uan",
        1,
        "firm"
      ],
      [
        "meninge",
        1,
        "firm"
      ],
      [
        "den",
        1,
        "firm"
      ],
      [
        "uierden",
        1,
        "firm"
      ],
      [
        "hier",
        1,
        "firm"
      ],
      [
        "op",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "syn",
        1,
        "firm"
      ],
      [
        "om",
        1,
        "firm"
      ],
      [
        "den",
        1,
        "firm"
      ],
      [
        "negenden",
        1,
        "firm"
      ],
      [
        "deses",
        1,
        "firm"
      ],
      [
        "tot",
        1,
        "firm"
      ],
      [
        "swol",
        1,
        "firm"
      ],
      [
        "an",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "comen",
        1,
        "firm"
      ],
      [
        "waer",
        1,
        "firm"
      ],
      [
        "tegen",
        1,
        "firm"
      ],
      [
        "gy",
        1,
        "firm"
      ],
      [
        "niet",
        1,
        "firm"
      ],
      [
        "sult",
        1,
        "firm"
      ],
      [
        "laten",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "iden",
        0,
        "clerk_slip"
      ],
      [
        "wt",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "graefschap",
        1,
        "firm"
      ],
      [
        "bentem",
        1,
        "firm"
      ],
      [
        "by",
        1,
        "firm"
      ],
      [
        "u",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "bescheiden",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "ons",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "anwysinge",
        1,
        "firm"
      ],
      [
        "uan",
        1,
        "firm"
      ],
      [
        "de",
        1,
        "firm"
      ],
      [
        "wech",
        1,
        "firm"
      ],
      [
        "op",
        1,
        "firm"
      ],
      [
        "lingen",
        1,
        "firm"
      ],
      [
        "doen",
        1,
        "firm"
      ],
      [
        "mogen",
        1,
        "firm"
      ]
    ],
    "B": [
      [
        "op",
        1,
        "firm"
      ],
      [
        "swol",
        1,
        "firm"
      ],
      [
        "laten",
        1,
        "firm"
      ],
      [
        "weten",
        1,
        "firm"
      ]
    ],
    "C": [
      [
        "oick",
        1,
        "firm"
      ],
      [
        "beslelt",
        0,
        "clerk_slip"
      ],
      [
        "diuerse",
        1,
        "firm"
      ],
      [
        "personen",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "ons",
        1,
        "firm"
      ],
      [
        "alle",
        1,
        "firm"
      ],
      [
        "contschap",
        1,
        "firm"
      ],
      [
        "wt",
        1,
        "firm"
      ],
      [
        "het",
        1,
        "firm"
      ],
      [
        "oldamt",
        1,
        "firm"
      ],
      [
        "na",
        1,
        "firm"
      ],
      [
        "couoorden",
        1,
        "firm"
      ],
      [
        "ende",
        1,
        "firm"
      ],
      [
        "an",
        1,
        "firm"
      ],
      [
        "u",
        1,
        "firm"
      ],
      [
        "sullen",
        1,
        "firm"
      ],
      [
        "brengen",
        1,
        "firm"
      ]
    ],
    "D": [
      [
        "datelich",
        1,
        "firm"
      ],
      [
        "op",
        1,
        "firm"
      ],
      [
        "swol",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "gemote",
        1,
        "firm"
      ],
      [
        "schicken",
        1,
        "firm"
      ]
    ],
    "E": [
      [
        "so",
        1,
        "firm"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "uiant",
        1,
        "firm"
      ],
      [
        "met",
        1,
        "firm"
      ],
      [
        "enige",
        1,
        "firm"
      ],
      [
        "ruterie",
        1,
        "firm"
      ],
      [
        "ouer",
        1,
        "firm"
      ],
      [
        "het",
        1,
        "firm"
      ],
      [
        "moer",
        1,
        "firm"
      ],
      [
        "passeerde",
        1,
        "firm"
      ],
      [
        "holt",
        1,
        "firm"
      ],
      [
        "twe",
        1,
        "firm"
      ],
      [
        "an",
        0,
        "clerk_slip"
      ],
      [
        "die",
        1,
        "firm"
      ],
      [
        "beste",
        1,
        "firm"
      ],
      [
        "stucken",
        1,
        "firm"
      ],
      [
        "geschuts",
        1,
        "firm"
      ],
      [
        "tegen",
        1,
        "firm"
      ],
      [
        "onse",
        1,
        "firm"
      ],
      [
        "ancomste",
        1,
        "firm"
      ],
      [
        "gereet",
        1,
        "firm"
      ]
    ]
  },
  "8928": {
    "A": [
      [
        "dewyl",
        1,
        "firm"
      ],
      [
        "wy",
        1,
        "firm"
      ],
      [
        "gedenken",
        1,
        "firm"
      ],
      [
        "met",
        1,
        "firm"
      ],
      [
        "het",
        1,
        "firm"
      ],
      [
        "leger",
        1,
        "firm"
      ],
      [
        "derwerts",
        1,
        "firm"
      ],
      [
        "te",
        1,
        "firm"
      ],
      [
        "comen",
        1,
        "firm"
      ]
    ],
    "B": [
      [
        "of",
        1,
        "firm"
      ],
      [
        "wy",
        1,
        "firm"
      ],
      [
        "daer",
        1,
        "firm"
      ],
      [
        "met",
        1,
        "firm"
      ],
      [
        "den",
        1,
        "firm"
      ],
      [
        "leger",
        1,
        "firm"
      ],
      [
        "des",
        1,
        "firm"
      ],
      [
        "uiants",
        1,
        "firm"
      ],
      [
        "deurtocht",
        1,
        "firm"
      ],
      [
        "na",
        1,
        "firm"
      ],
      [
        "{Groningen}",
        0,
        "nomenclator"
      ],
      [
        "oeck",
        1,
        "firm"
      ],
      [
        "sullen",
        1,
        "firm"
      ],
      [
        "beletten",
        1,
        "firm"
      ],
      [
        "connen",
        1,
        "firm"
      ]
    ]
  }
}

EXPECTED_SCORES = {
    "8924": (98, 102, 96.1),
    "8925": (78, 81, 96.3),
    "8926": (92, 95, 96.8),
    "8928": (23, 24, 95.8),
}


def parse_tsv(text: str) -> list[dict[str, str]]:
    return list(csv.DictReader(text.splitlines(), delimiter="\t"))


def extract_details_tsv(md_text: str, marker: str) -> str:
    pat = re.compile(
        r"<summary>" + re.escape(marker) + r"</summary>\s*```tsv\n(.*?)\n```",
        re.DOTALL,
    )
    m = pat.search(md_text)
    if not m:
        raise AssertionError(f"Missing inline <details> block for {marker}")
    return m.group(1) + "\n"


def main() -> int:
    key_rows = parse_tsv(EMBEDDED_KEY_TSV)
    tok_rows = parse_tsv(EMBEDDED_TOKENS_TSV)
    aud_rows = parse_tsv(EMBEDDED_DIFF_AUDIT_TSV)

    # 1. Key hygiene: unique tokens, deterministic letter values, zero 0-occurrence entries
    key_map: dict[str, dict[str, str]] = {}
    letter_vals: dict[str, str] = {}
    for r in key_rows:
        t = r["token"]
        if t in key_map:
            raise AssertionError(f"Duplicate key token: {t}")
        key_map[t] = r
        if r["kind"] == "letter":
            v = r["value"]
            if v in letter_vals:
                raise AssertionError(f"Duplicate letter value {v} for {t} and {letter_vals[v]}")
            letter_vals[v] = t

    # 2. Replay all 56 cipher lines across 8924, 8925, 8926, 8928
    occ = Counter()
    occ_by_cat: dict[str, Counter[str]] = defaultdict(Counter)
    run_dec: dict[tuple[str, str], str] = defaultdict(str)
    for r in tok_rows:
        cat = r["catalogue"]
        run = r["run"]
        toks = r["tokens"].split()
        if len(toks) != int(r["token_count"]):
            raise AssertionError(f"Token count mismatch on {r['line_id']}")
        pieces = []
        for t in toks:
            if t not in key_map:
                raise AssertionError(f"Unknown token {t} on {r['line_id']}")
            occ[t] += 1
            occ_by_cat[cat][t] += 1
            kr = key_map[t]
            if kr["kind"] == "letter":
                pieces.append(kr["value"])
            elif kr["kind"] == "place":
                pieces.append("{" + kr["value"] + "}")
            elif kr["kind"] == "cancelled":
                pieces.append("[STRUCK]")
        got_line = "".join(pieces) or "-"
        if got_line != r["raw_decode"]:
            raise AssertionError(f"Line decode mismatch on {r['line_id']}: {got_line} != {r['raw_decode']}")
        if got_line != "-":
            run_dec[(cat, run)] += got_line

    # 3. Verify zero-occurrence hygiene and exact per-letter occurrence counts in key.tsv
    for t, kr in key_map.items():
        if occ[t] < 1:
            raise AssertionError(f"Zero-occurrence key entry: {t}")
        if occ[t] != int(kr["total_occ"]):
            raise AssertionError(f"Total occurrence mismatch for {t}: {occ[t]} != {kr['total_occ']}")
        for cat in ("8924", "8925", "8926", "8928"):
            if occ_by_cat[cat][t] != int(kr[f"occ_{cat}"]):
                raise AssertionError(f"Per-letter occurrence mismatch for {t} in {cat}")

    # 4. Verify exact word-stream alignment and strict unmodified whole-word shares
    total_firm = 0
    total_words = 0
    for cat in ("8924", "8925", "8926", "8928"):
        firm = 0
        tot = 0
        for run, wlist in EMBEDDED_WORD_STREAMS[cat].items():
            joined = "".join(w for w, _, _ in wlist)
            if joined != run_dec[(cat, run)]:
                raise AssertionError(f"Run mismatch {cat}{run}: {joined} != {run_dec[(cat, run)]}")
            for w, is_firm, tag in wlist:
                tot += 1
                if is_firm:
                    if not re.fullmatch(r"[a-z]+", w):
                        raise AssertionError(f"Non-alphabetic word marked firm: {cat}{run} {w}")
                    firm += 1
        exp_f, exp_t, exp_pct = EXPECTED_SCORES[cat]
        got_pct = round(firm / tot * 100.0, 1)
        if (firm, tot, got_pct) != (exp_f, exp_t, exp_pct):
            raise AssertionError(f"Score mismatch for {cat}: ({firm}, {tot}, {got_pct}) != {EXPECTED_SCORES[cat]}")
        total_firm += firm
        total_words += tot
        print(f"Cat #{cat}: {firm}/{tot} ({got_pct:.1f}%) strict unmodified alphabetic whole words [OK]")

    print(
        f"4-letter total: {total_firm}/{total_words} ({total_firm / total_words * 100.0:.1f}%) | "
        f"Active keys: {len(key_map)} ({sum(1 for c in occ.values() if c >= 2)} >=2x, "
        f"{sum(1 for c in occ.values() if c == 1)} singletons, 0 zero-occ) | "
        f"Audit entries: {len(aud_rows)}"
    )

    # 5. In-place sibling file and SHA-256 parity checks (skipped cleanly in standalone empty dir)
    here = pathlib.Path(__file__).resolve().parent
    sibling_tsvs = [
        ("key.tsv", EMBEDDED_KEY_TSV),
        ("tokens.tsv", EMBEDDED_TOKENS_TSV),
        ("diff_audit.tsv", EMBEDDED_DIFF_AUDIT_TSV),
    ]
    if all((here / fn).is_file() for fn, _ in sibling_tsvs):
        for fn, expected in sibling_tsvs:
            raw = (here / fn).read_bytes()
            if b"\r" in raw or raw.startswith(b"\xef\xbb\xbf"):
                raise AssertionError(f"Line-ending or BOM defect in {fn}")
            if raw.decode("utf-8") != expected:
                raise AssertionError(f"On-disk {fn} differs from embedded canonical TSV")

        draft_p = here / "ISSUE_DRAFT_ewsum1593.md"
        if draft_p.is_file():
            draft_raw = draft_p.read_bytes()
            if b"\r" in draft_raw or draft_raw.startswith(b"\xef\xbb\xbf"):
                raise AssertionError("Line-ending or BOM defect in ISSUE_DRAFT_ewsum1593.md")
            draft_txt = draft_raw.decode("utf-8")
            if len(draft_txt) > 65536:
                raise AssertionError(f"ISSUE_DRAFT_ewsum1593.md exceeds 65,536 chars ({len(draft_txt)})")
            if extract_details_tsv(draft_txt, "Full key.tsv (42 active entries, 0 zero-occurrence)") != EMBEDDED_KEY_TSV:
                raise AssertionError("Inline key.tsv mismatch in ISSUE_DRAFT_ewsum1593.md")
            if extract_details_tsv(draft_txt, "Full tokens.tsv (56 lines, 1,830 tokens across Cat #8924, #8925, #8926, #8928)") != EMBEDDED_TOKENS_TSV:
                raise AssertionError("Inline tokens.tsv mismatch in ISSUE_DRAFT_ewsum1593.md")
            if extract_details_tsv(draft_txt, "Full diff_audit.tsv (54 bare-ink audit rows)") != EMBEDDED_DIFF_AUDIT_TSV:
                raise AssertionError("Inline diff_audit.tsv mismatch in ISSUE_DRAFT_ewsum1593.md")

        vj_p = here / "ewsum1593_verified.json"
        if vj_p.is_file():
            vj = json.loads(vj_p.read_text(encoding="utf-8"))
            for item in vj.get("packet_files", []):
                fp = here / item["file"]
                actual_sha = hashlib.sha256(fp.read_bytes()).hexdigest()
                if actual_sha != item["sha256"]:
                    raise AssertionError(f"SHA-256 mismatch for {item['file']}: {actual_sha} != {item['sha256']}")
        print("In-place TSV, inline <details>, and SHA-256 parity checks: PASS")
    else:
        print("Standalone mode (no sibling packet files): self-contained verification PASS")

    return 0


if __name__ == "__main__":
    sys.exit(main())
