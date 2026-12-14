import html, json, math, os, random, re, unicodedata
from collections import Counter, defaultdict

WORK = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\lingua_ignota_work"
raw = open(os.path.join(WORK, "unmasqued.html"), encoding="utf8", errors="ignore").read()

# Parse every glossary entry from unmasqued.html
# Format: <strong style="color: #860B28;">English...:</strong> LI_WORD <small ...>(<em>Latin gloss: ...; German gloss: ...; #0001</em>)</small>
pat = re.compile(
    r'<strong[^>]*>(.*?)</strong>\s*([^<\r\n]+?)\s*<small[^>]*>\s*\(<em>(.*?)</em>\)\s*</small>',
    re.S | re.I
)

entries_by_num = {}
dup_count = 0
for m in pat.finditer(raw):
    eng_raw, li_raw, meta_raw = m.group(1), m.group(2), m.group(3)
    eng = html.unescape(re.sub(r"<[^>]+>", " ", eng_raw)).strip().rstrip(":").strip()
    eng = re.sub(r"\s+", " ", eng)
    li_word = html.unescape(li_raw).strip()
    meta = html.unescape(re.sub(r"<[^>]+>", " ", meta_raw)).strip()
    mnum = re.search(r"#(\d+)", meta)
    if not mnum:
        continue
    num = int(mnum.group(1))
    lat_m = re.search(r"Latin gloss:\s*([^;#]+)", meta, re.I)
    ger_m = re.search(r"German gloss:\s*([^;#]+)", meta, re.I)
    lat = lat_m.group(1).strip() if lat_m else ""
    ger = ger_m.group(1).strip() if ger_m else ""
    # Take primary LI word if variants separated by comma/slash
    li_primary = re.split(r"[,;/()]", li_word)[0].strip()
    li_clean = re.sub(r"[^A-Za-z]", "", li_primary).lower()
    if not li_clean:
        continue
    if num in entries_by_num:
        dup_count += 1
        continue
    entries_by_num[num] = {
        "num": num,
        "li": li_primary,
        "li_clean": li_clean,
        "li_all": li_word,
        "eng": eng,
        "lat": lat,
        "ger": ger,
    }

entries = [entries_by_num[k] for k in sorted(entries_by_num)]
print(f"Parsed {len(entries)} unique numbered entries (#{entries[0]['num']}..#{entries[-1]['num']}, {dup_count} dups skipped)")
json.dump(entries, open(os.path.join(WORK, "lingua_ignota_1011.json"), "w", encoding="utf8"), ensure_ascii=False, indent=2)

# Check missing numbers
missing = sorted(set(range(1, entries[-1]["num"] + 1)) - set(entries_by_num.keys()))
print(f"Missing numbers ({len(missing)}): {missing[:25]}")

# =====================================================================
# TEST 1: PHONOLOGY, LENGTH, LETTER & SUFFIX PROFILE
# =====================================================================
li_words = [e["li_clean"] for e in entries]
all_chars = "".join(li_words)
cc = Counter(all_chars)
tot_ch = len(all_chars)
print("\n=== TEST 1: PHONOLOGICAL & ORTHOGRAPHIC FINGERPRINT ===")
print(f"Total chars: {tot_ch} | Mean length: {tot_ch/len(li_words):.2f} chars | Min/Max: {min(len(w) for w in li_words)}/{max(len(w) for w in li_words)}")
vowels = sum(cc[v] for v in "aeiouy")
print(f"Vowel ratio: {100*vowels/tot_ch:.1f}% | 'z' frequency: {cc['z']} ({100*cc['z']/tot_ch:.2f}% — vs ~0.1% in Latin, ~1.2% in German!)")
print("Top 15 letters:", [(k, f"{100*v/tot_ch:.1f}%") for k, v in cc.most_common(15)])
print("Words containing 'z':", sum(1 for w in li_words if 'z' in w), f"({100*sum(1 for w in li_words if 'z' in w)/len(li_words):.1f}%)")
print("Words ending in 'z' :", sum(1 for w in li_words if w.endswith('z')), f"({100*sum(1 for w in li_words if w.endswith('z'))/len(li_words):.1f}%)")

end1 = Counter(w[-1] for w in li_words)
end2 = Counter(w[-2:] for w in li_words if len(w) >= 2)
end3 = Counter(w[-3:] for w in li_words if len(w) >= 3)
print("Top 10 final letters :", end1.most_common(10))
print("Top 15 2-char endings:", end2.most_common(15))
print("Top 15 3-char endings:", end3.most_common(15))

# =====================================================================
# TEST 2: DISGUISED COGNATE FORENSICS (LATIN & GERMAN vs 1,000 PERMUTATIONS!)
# =====================================================================
def norm_gloss(g):
    g = unicodedata.normalize("NFKD", g).encode("ascii", "ignore").decode("ascii").lower()
    # take first word or all words
    ws = [re.sub(r"[^a-z]", "", x) for x in re.split(r"[,;/\s]+", g)]
    return [w for w in ws if len(w) >= 2]

def norm_phon(w):
    # Light medieval German/Latin phonetic normalization (v/u/w->u, j/y->i, c/k/q->k, ph->f, th->t, z/s->s)
    w = w.lower().replace("ph", "f").replace("th", "t").replace("ch", "h").replace("sch", "s")
    w = w.replace("v", "u").replace("w", "u").replace("j", "i").replace("y", "i").replace("q", "k").replace("c", "k")
    return w

def lev(a, b):
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j-1] + 1, prev[j-1] + (0 if ca == cb else 1)))
        prev = cur
    return prev[-1]

def sim(a, b):
    if not a or not b: return 0.0
    return 1.0 - lev(a, b) / max(len(a), len(b))

def cskel(w):
    return re.sub(r"[aeiouy]", "", norm_phon(w))

def best_gloss_sim(li_w, gloss_words):
    if not gloss_words: return 0.0, ""
    np_li = norm_phon(li_w)
    best = (0.0, "")
    for gw in gloss_words:
        s = sim(np_li, norm_phon(gw))
        if s > best[0]:
            best = (s, gw)
    return best

def best_init_match(li_w, gloss_words):
    if not gloss_words: return 0
    c0 = norm_phon(li_w)[0]
    return 1 if any(norm_phon(gw)[0] == c0 for gw in gloss_words) else 0

lat_pairs = [(e["num"], e["li_clean"], norm_gloss(e["lat"]), e["li"], e["lat"], e["eng"]) for e in entries if norm_gloss(e["lat"])]
ger_pairs = [(e["num"], e["li_clean"], norm_gloss(e["ger"]), e["li"], e["ger"], e["eng"]) for e in entries if norm_gloss(e["ger"])]

def test_cognate_signal(pairs, name, n_perm=500):
    rng = random.Random(42)
    real_sims = [best_gloss_sim(li, gs)[0] for _, li, gs, _, _, _ in pairs]
    real_inits = [best_init_match(li, gs) for _, li, gs, _, _, _ in pairs]
    mean_sim = sum(real_sims) / len(real_sims)
    mean_init = sum(real_inits) / len(real_inits)

    # Shuffled controls (pair LI word i with random gloss j!)
    lis = [p[1] for p in pairs]
    glosses = [p[2] for p in pairs]
    psims = []; pinits = []
    for _ in range(n_perm):
        sh = glosses[:]; rng.shuffle(sh)
        psims.append(sum(best_gloss_sim(li, gs)[0] for li, gs in zip(lis, sh)) / len(lis))
        pinits.append(sum(best_init_match(li, gs) for li, gs in zip(lis, sh)) / len(lis))
    mu_s = sum(psims)/n_perm; sd_s = (sum((x-mu_s)**2 for x in psims)/n_perm)**0.5 or 1e-9
    mu_i = sum(pinits)/n_perm; sd_i = (sum((x-mu_i)**2 for x in pinits)/n_perm)**0.5 or 1e-9
    z_s = (mean_sim - mu_s) / sd_s
    z_i = (mean_init - mu_i) / sd_i
    print(f"\n=== TEST 2 ({name}, n={len(pairs)}) ===")
    print(f"  Phon-normalized Edit Sim: REAL={mean_sim:.4f} vs {n_perm} shuffles {mu_s:.4f}+/-{sd_s:.4f}  -->  z = {z_s:+.2f} sigma !!")
    print(f"  Same-Initial-Sound Rate : REAL={100*mean_init:.2f}% vs {n_perm} shuffles {100*mu_i:.2f}%+/-{100*sd_i:.2f}%  -->  z = {z_i:+.2f} sigma !!")
    # Top 25 closest disguised cognates
    scored = []
    for num, li, gs, li_orig, g_orig, eng in pairs:
        sc, gw = best_gloss_sim(li, gs)
        scored.append((sc, num, li_orig, gw, eng, g_orig))
    scored.sort(key=lambda x: (-x[0], x[1]))
    print(f"  Top 25 closest {name} disguised cognates:")
    for sc, num, li_o, gw, eng, _ in scored[:25]:
        print(f"    #{num:04d} {li_o:18s} <-> {gw:16s} (sim={sc:.2f}) | {eng}")

test_cognate_signal(lat_pairs, "LATIN GLOSSES", n_perm=400)
test_cognate_signal(ger_pairs, "MIDDLE HIGH GERMAN GLOSSES", n_perm=400)

# =====================================================================
# TEST 3: SEQUENTIAL PRIMING / LIVE COMPOSITION AUTOCORRELATION (#1 -> #1011!)
# =====================================================================
print("\n=== TEST 3: SEQUENTIAL COMPOSITION AUTOCORRELATION (MANUSCRIPT ORDER #1..#1011) ===")
rng = random.Random(123)
for lag in [1, 2, 3, 5, 10]:
    n_pairs = len(li_words) - lag
    real_init = sum(1 for i in range(n_pairs) if li_words[i][0] == li_words[i+lag][0]) / n_pairs
    real_end2 = sum(1 for i in range(n_pairs) if li_words[i][-2:] == li_words[i+lag][-2:]) / n_pairs
    real_sim  = sum(sim(li_words[i], li_words[i+lag]) for i in range(n_pairs)) / n_pairs
    # 300 shuffled orderings
    ci = []; ce = []; cs = []
    for _ in range(300):
        sh = li_words[:]; rng.shuffle(sh)
        ci.append(sum(1 for i in range(n_pairs) if sh[i][0] == sh[i+lag][0]) / n_pairs)
        ce.append(sum(1 for i in range(n_pairs) if sh[i][-2:] == sh[i+lag][-2:]) / n_pairs)
        cs.append(sum(sim(sh[i], sh[i+lag]) for i in range(n_pairs)) / n_pairs)
    def zstat(val, arr):
        mu = sum(arr)/len(arr)
        sd = (sum((x-mu)**2 for x in arr)/len(arr))**0.5 or 1e-9
        return mu, sd, (val-mu)/sd
    mi, si, zi = zstat(real_init, ci)
    me, se, ze = zstat(real_end2, ce)
    ms, ss, zs = zstat(real_sim, cs)
    print(f"  LAG {lag:2d}: InitMatch={100*real_init:5.2f}% (ctrl {100*mi:4.2f}%, z={zi:+6.2f}s) | End2Match={100*real_end2:5.2f}% (ctrl {100*me:4.2f}%, z={ze:+6.2f}s) | EditSim={real_sim:.4f} (ctrl {ms:.4f}, z={zs:+6.2f}s)")
