import json, math, os, re, random, sys
from collections import Counter
import numpy as np

BASE = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\enochian_work"
CORPUS = json.load(open(os.path.join(BASE, "enochian_corpus.json"), encoding="utf-8"))
DEE_ENG = open(os.path.join(BASE, "dee_1584_english.txt"), encoding="utf-8").read().split()
HILDEGARD_PATH = r"C:\Users\kabel\.gemini\antigravity-cli\brain\8baf158a-d354-4d99-bb10-fea78354f859\scratch\lingua_ignota_work\lingua_ignota_1011.json"
OUT_PATH = os.path.join(BASE, "enochian_phonology_report.json")

# Core Biblical / Theological / Renaissance concept parallel table:
# English concept -> (Latin, Transliterated Hebrew, Transliterated Greek, Welsh, Finnish [NEGATIVE CONTROL])
PARALLEL_CONCEPTS = {
    "god": ("deus", "elohim", "theos", "duw", "jumala"),
    "lord": ("dominus", "adonai", "kyrios", "arglwydd", "herra"),
    "king": ("rex", "melek", "basileus", "brenin", "kuningas"),
    "justice": ("iustitia", "tsedeq", "dikaiosyne", "cyfiawnder", "oikeus"),
    "truth": ("veritas", "emet", "aletheia", "gwirionedd", "totuus"),
    "fire": ("ignis", "esh", "pyr", "tan", "tuli"),
    "flame": ("flamma", "lahav", "phlox", "fflam", "liekki"),
    "water": ("aqua", "mayim", "hydor", "dwr", "vesi"),
    "earth": ("terra", "erets", "ge", "daear", "maa"),
    "heaven": ("caelum", "shamayim", "ouranos", "nef", "taivas"),
    "wind": ("ventus", "ruach", "anemos", "gwynt", "tuuli"),
    "wing": ("ala", "kanaf", "pteron", "adain", "siipi"),
    "wings": ("alae", "kenafayim", "ptera", "adenydd", "siivet"),
    "voice": ("vox", "qol", "phone", "llais", "aani"),
    "sun": ("sol", "shemesh", "helios", "haul", "aurinko"),
    "moon": ("luna", "yareach", "selene", "lleuad", "kuu"),
    "star": ("stella", "kokhav", "aster", "seren", "tahti"),
    "light": ("lux", "or", "phos", "golau", "valo"),
    "darkness": ("tenebrae", "choshekh", "skotos", "tywyllwch", "pimeys"),
    "spirit": ("spiritus", "ruach", "pneuma", "ysbryd", "henki"),
    "angel": ("angelus", "malakh", "angelos", "angel", "enkeli"),
    "power": ("potestas", "koach", "dynamis", "gallu", "voima"),
    "mighty": ("potens", "gibbor", "dynatos", "cedyrn", "mahtava"),
    "reign": ("regno", "malakh", "basileuo", "teyrnasu", "hallita"),
    "say": ("dico", "amar", "lego", "dweud", "sanoa"),
    "saith": ("dicit", "amar", "legei", "meddai", "sanoo"),
    "speak": ("loquor", "dabar", "laleo", "siarad", "puhua"),
    "circle": ("circulus", "chug", "kyklos", "cylch", "ympyra"),
    "hand": ("manus", "yad", "cheir", "llaw", "kasi"),
    "hands": ("manus", "yadayim", "cheires", "dwylo", "kadet"),
    "foot": ("pes", "regel", "pous", "troed", "jalka"),
    "feet": ("pedes", "raglayim", "podes", "traed", "jalat"),
    "eye": ("oculus", "ayin", "ophthalmos", "llygad", "silma"),
    "eyes": ("oculi", "eynayim", "ophthalmoi", "llygaid", "silmat"),
    "mouth": ("os", "peh", "stoma", "ceg", "suu"),
    "head": ("caput", "rosh", "kephale", "pen", "paa"),
    "heart": ("cor", "lev", "kardia", "calon", "sydan"),
    "south": ("meridies", "darom", "notos", "de", "etela"),
    "north": ("septentrio", "tsafon", "boreas", "gogledd", "pohjoinen"),
    "east": ("oriens", "qedem", "anatole", "dwyrain", "ita"),
    "west": ("occidens", "maarav", "dysis", "gorllewin", "lansi"),
    "thunder": ("tonitru", "raam", "bronte", "taran", "ukkonen"),
    "sword": ("gladius", "cherev", "machaira", "cleddyf", "miekka"),
    "house": ("domus", "bayit", "oikos", "ty", "talo"),
    "seat": ("sedes", "kisse", "thronos", "sedd", "istuin"),
    "throne": ("thronus", "kisse", "thronos", "gorsedd", "valtaistuin"),
    "wrath": ("ira", "af", "orge", "digofaint", "viha"),
    "fury": ("furor", "chemah", "thymos", "cynddaredd", "raivo"),
    "mercy": ("misericordia", "chesed", "eleos", "trugaredd", "armo"),
    "comfort": ("solatium", "nechamah", "paraklesis", "cysur", "lohdutus"),
    "life": ("vita", "chayyim", "zoe", "bywyd", "elama"),
    "death": ("mors", "mavet", "thanatos", "marwolaeth", "kuolema"),
    "son": ("filius", "ben", "huios", "mab", "poika"),
    "sons": ("filii", "banim", "huioi", "meibion", "pojat"),
    "daughter": ("filia", "bat", "thygater", "merch", "tytar"),
    "daughters": ("filiae", "banot", "thygateres", "merched", "tyttaret"),
    "man": ("homo", "adam", "anthropos", "dyn", "ihminen"),
    "virgin": ("virgo", "betulah", "parthenos", "morwyn", "neitsyt"),
    "glory": ("gloria", "kavod", "doxa", "gogoniant", "kunnia"),
    "praise": ("laus", "tehillah", "ainos", "clod", "ylistys"),
    "wonder": ("miraculum", "pele", "thauma", "rhyfeddod", "ihme"),
    "time": ("tempus", "et", "chronos", "amser", "aika"),
    "day": ("dies", "yom", "hemera", "dydd", "paiva"),
    "night": ("nox", "laylah", "nyx", "nos", "yo"),
    "first": ("primus", "rishon", "protos", "cyntaf", "ensimmainen"),
    "second": ("secundus", "sheni", "deuteros", "ail", "toinen"),
    "third": ("tertius", "shelishi", "tritos", "trydydd", "kolmas"),
    "fourth": ("quartus", "revii", "tetartos", "pedwerydd", "neljas"),
    "one": ("unus", "echad", "heis", "un", "yksi"),
    "three": ("tres", "shalosh", "treis", "tri", "kolme"),
    "four": ("quattuor", "arba", "tettares", "pedwar", "nelja"),
    "five": ("quinque", "chamesh", "pente", "pump", "viisi"),
    "seven": ("septem", "sheva", "hepta", "saith", "seitseman"),
    "nine": ("novem", "tesha", "ennea", "naw", "yhdeksan"),
    "ten": ("decem", "eser", "deka", "deg", "kymmenen"),
    "come": ("veni", "bo", "erchomai", "dod", "tulla"),
    "move": ("move", "nua", "kineo", "symud", "liikkua"),
    "appear": ("appare", "raah", "phaino", "ymddangos", "ilmestya"),
    "open": ("aperi", "patach", "anoigo", "agor", "avata"),
    "make": ("facio", "asah", "poieo", "gwneud", "tehda"),
    "give": ("do", "natan", "didomi", "rhoi", "antaa"),
    "know": ("scio", "yada", "ginosko", "gwybod", "tietaa"),
    "understand": ("intelligo", "bin", "syniemi", "deall", "ymmartaa"),
    "see": ("video", "raah", "horao", "gweld", "nahda"),
    "hear": ("audio", "shama", "akouo", "clywed", "kuulla"),
    "dwell": ("habito", "yashav", "oikeo", "preswylio", "asua"),
    "live": ("vivo", "chayah", "zao", "byw", "elaa"),
    "die": ("morior", "mut", "thnesko", "marw", "kuolla"),
    "burn": ("uro", "saraf", "kaio", "llosgi", "palaa"),
    "shine": ("luceo", "or", "lampo", "disgleirio", "loistaa"),
    "fall": ("cado", "nafal", "pipto", "syrthio", "kaatua"),
    "rise": ("surgo", "qum", "egeiro", "codi", "nousta"),
    "enter": ("intro", "bo", "eiserchomai", "mynd", "astua"),
    "prepare": ("paro", "kun", "hetoimazo", "paratoi", "valmistaa"),
    "govern": ("guberno", "mashal", "kybernao", "llywodraethu", "hallita"),
    "judge": ("iudico", "shafat", "krino", "barnu", "tuomita"),
    "judgment": ("iudicium", "mishpat", "krisis", "barn", "tuomio"),
    "angelic": ("angelicus", "malakh", "angelikos", "angylaidd", "enkelimainen"),
    "holy": ("sanctus", "qadosh", "hagios", "sanctaidd", "pyha"),
    "wicked": ("malus", "rasha", "poneros", "drwg", "paha"),
    "evil": ("malum", "ra", "kakos", "drwg", "pahuus"),
    "good": ("bonus", "tov", "agathos", "da", "hyva"),
    "great": ("magnus", "gadol", "megas", "mawr", "suuri"),
    "new": ("novus", "chadash", "kainos", "newydd", "uusi"),
    "old": ("vetus", "zaqen", "palaios", "hen", "vanha"),
    "long": ("longus", "arokh", "makros", "hir", "pitka"),
    "high": ("altus", "ram", "hypselos", "uchel", "korkea"),
    "strong": ("fortis", "chazaq", "ischyros", "cryf", "vahva"),
    "sweet": ("dulcis", "matoq", "glykys", "melys", "makea"),
    "bitter": ("amarus", "mar", "pikros", "chwerw", "katkera"),
    "clean": ("mundus", "tahor", "katharos", "glan", "puhdas"),
    "sin": ("peccatum", "chatat", "hamartia", "pechod", "synti"),
    "law": ("lex", "torah", "nomos", "cyfraith", "laki"),
    "name": ("nomen", "shem", "onoma", "enw", "nimi"),
    "number": ("numerus", "mispar", "arithmos", "rhif", "luku"),
    "measure": ("mensura", "middah", "metron", "mesur", "mitta"),
    "balance": ("statera", "moznayim", "zygos", "clorian", "vaaka"),
    "crown": ("corona", "atarah", "stephanos", "coron", "kruunu"),
    "garment": ("vestimentum", "beged", "himation", "dilledyn", "vaate"),
    "vessel": ("vas", "keli", "skeuos", "llestr", "astia"),
    "stone": ("lapis", "even", "lithos", "carreg", "kivi"),
    "mountain": ("mons", "har", "oros", "mynydd", "vuori"),
    "sea": ("mare", "yam", "thalassa", "mor", "meri"),
    "river": ("flumen", "nahar", "potamos", "afon", "joki"),
    "air": ("aer", "avir", "aer", "awyr", "ilma"),
    "cloud": ("nubes", "anan", "nephele", "cwmwl", "pilvi"),
    "lightning": ("fulgur", "baraq", "astrape", "mellt", "salama"),
    "dragon": ("draco", "tannin", "drakon", "draig", "lohikaarme"),
    "lion": ("leo", "aryeh", "leon", "llew", "leijona"),
    "beast": ("bestia", "chayyah", "therion", "bwystfil", "peto"),
    "seed": ("semen", "zera", "sperma", "had", "siemen"),
    "fruit": ("fructus", "peri", "karpos", "ffrwyth", "hedelma"),
    "tree": ("arbor", "ets", "dendron", "coeden", "puu"),
    "blood": ("sanguis", "dam", "haima", "gwaed", "veri"),
    "flesh": ("caro", "basar", "sarx", "cnawd", "liha"),
    "bone": ("os", "etsem", "osteon", "asgwrn", "luu"),
    "soul": ("anima", "nefesh", "psyche", "enaid", "sielu"),
    "mind": ("mens", "lev", "nous", "meddwl", "mieli"),
    "wisdom": ("sapientia", "chokhmah", "sophia", "doethineb", "viisaus"),
    "secret": ("secretum", "sod", "mysterion", "cyfrinach", "salaisuus"),
    "mystery": ("mysterium", "raz", "mysterion", "dirgelwch", "mysteeri"),
    "key": ("clavis", "mafteach", "kleis", "allwedd", "avain"),
    "door": ("ostium", "delet", "thyra", "drws", "ovi"),
    "city": ("civitas", "ir", "polis", "dinas", "kaupunki"),
    "kingdom": ("regnum", "mamlakhah", "basileia", "teyrnas", "valtakunta"),
    "place": ("locus", "maqom", "topos", "lle", "paikka"),
    "way": ("via", "derekh", "hodos", "ffordd", "tie"),
    "end": ("finis", "qets", "telos", "diwedd", "loppu"),
    "beginning": ("principium", "reshit", "arche", "dechrau", "alku"),
    "behold": ("ecce", "hinneh", "idou", "wele", "katso"),
    "and": ("et", "ve", "kai", "ac", "ja"),
    "not": ("non", "lo", "ou", "nid", "ei"),
    "all": ("omnis", "kol", "pas", "pob", "kaikki"),
    "with": ("cum", "im", "syn", "gyda", "kanssa"),
    "in": ("in", "be", "en", "yn", "ssa"),
    "of": ("de", "shel", "ek", "o", "sta"),
    "over": ("super", "al", "hyper", "dros", "yli"),
    "under": ("sub", "tachat", "hypo", "dan", "alla"),
    "among": ("inter", "ben", "metaxy", "ymysg", "keskella"),
    "because": ("quia", "ki", "hoti", "oherwydd", "koska"),
    "therefore": ("ergo", "lakhen", "oun", "felly", "siis"),
    "now": ("nunc", "attah", "nyn", "nawr", "nyt"),
    "ever": ("semper", "olam", "aei", "byth", "aina"),
    "for": ("nam", "ki", "gar", "canys", "silla"),
    "without": ("sine", "beli", "choris", "heb", "ilman"),
    "within": ("intra", "betokh", "entos", "o fewn", "sisalla"),
    "above": ("supra", "maal", "ano", "uwchben", "ylapuolella"),
    "below": ("infra", "mattah", "kato", "isod", "alapuolella"),
    "before": ("ante", "lifnei", "pro", "cyn", "ennen"),
    "after": ("post", "acharei", "meta", "ar ol", "jalkeen"),
}


def phon_class(s):
    """Coarse phonetic reduction (labial/coronal/velar/liquid/nasal/sibilant/vowel) for robust cross-language cognate detection."""
    s = re.sub(r"[^a-z]", "", (s or "").lower())
    mp = {
        "b": "P", "p": "P", "f": "P", "v": "P", "w": "P",
        "d": "T", "t": "T", "c": "K", "k": "K", "q": "K", "g": "K", "x": "K",
        "s": "S", "z": "S", "j": "S",
        "m": "M", "n": "N", "l": "L", "r": "R", "h": "H",
        "a": "V", "e": "V", "i": "V", "o": "V", "u": "V", "y": "V",
    }
    out = [mp.get(ch, ch) for ch in s]
    # Collapse consecutive identical phonetic classes
    dedup = []
    for x in out:
        if not dedup or dedup[-1] != x:
            dedup.append(x)
    return "".join(dedup)


def cons_skel(s):
    return re.sub(r"[aeiouy]", "", re.sub(r"[^a-z]", "", (s or "").lower()))


def norm_edit_sim(a, b):
    if not a or not b:
        return 0.0
    m, n = len(a), len(b)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev = dp[0]
        dp[0] = i
        ca = a[i - 1]
        for j in range(1, n + 1):
            tmp = dp[j]
            cost = 0 if ca == b[j - 1] else 1
            dp[j] = min(dp[j] + 1, dp[j - 1] + 1, prev + cost)
            prev = tmp
    return 1.0 - dp[n] / max(m, n)


def perm_cognate_test(pairs, n_perm=1000, seed=13):
    """
    Given [(enochian_word, donor_word), ...], run matched permutation control (N=1000)
    measuring initial-phonetic-class match AND phonetic edit similarity.
    """
    rng = random.Random(seed)
    en_p = [phon_class(a) for a, _ in pairs]
    do_p = [phon_class(b) for _, b in pairs]
    en_c = [cons_skel(a) for a, _ in pairs]
    do_c = [cons_skel(b) for _, b in pairs]
    n = len(pairs)

    def score_lists(ep, dp, ec, dc):
        init_m = sum(1 for a, b in zip(ep, dp) if a and b and a[0] == b[0]) / n
        psim = sum(norm_edit_sim(a, b) for a, b in zip(ep, dp)) / n
        csim = sum(norm_edit_sim(a, b) for a, b in zip(ec, dc)) / n
        return init_m, psim, csim

    obs_init, obs_psim, obs_csim = score_lists(en_p, do_p, en_c, do_c)
    p_inits, p_psims, p_csims = [], [], []
    idx = list(range(n))
    for _ in range(n_perm):
        rng.shuffle(idx)
        dp_s = [do_p[i] for i in idx]
        dc_s = [do_c[i] for i in idx]
        im, ps, cs = score_lists(en_p, dp_s, en_c, dc_s)
        p_inits.append(im)
        p_psims.append(ps)
        p_csims.append(cs)

    def zstat(obs, arr):
        mu, sd = float(np.mean(arr)), float(np.std(arr)) + 1e-9
        return round(obs, 4), round(mu, 4), round(sd, 4), round((obs - mu) / sd, 2)

    # Top individual cognate hits (highest phonetic similarity)
    scored = sorted(
        [(norm_edit_sim(phon_class(a), phon_class(b)) + 0.5 * norm_edit_sim(cons_skel(a), cons_skel(b)), a, b)
         for a, b in pairs],
        reverse=True,
    )
    return {
        "n_pairs": n,
        "init_match": dict(zip(["obs", "null_mu", "null_sd", "z"], zstat(obs_init, p_inits))),
        "phon_sim": dict(zip(["obs", "null_mu", "null_sd", "z"], zstat(obs_psim, p_psims))),
        "cons_sim": dict(zip(["obs", "null_mu", "null_sd", "z"], zstat(obs_csim, p_csims))),
        "top_hits": [(a, b, round(sc, 3)) for sc, a, b in scored[:12]],
    }


def char_entropies(words):
    stream = " ".join(w for w in words if w)
    n = len(stream)
    c1 = Counter(stream)
    c2 = Counter(stream[i:i+2] for i in range(n - 1))
    c3 = Counter(stream[i:i+3] for i in range(n - 2))
    def H(cnt):
        tot = sum(cnt.values())
        return -sum((v / tot) * math.log2(v / tot) for v in cnt.values())
    h1 = H(c1)
    h2_joint = H(c2)
    h3_joint = H(c3)
    h2_cond = h2_joint - h1
    h3_cond = h3_joint - h2_joint
    return {"H1": round(h1, 3), "H2_cond": round(h2_cond, 3), "H3_cond": round(h3_cond, 3)}


def directional_asymmetry(words):
    """
    Compute directional conditional entropy delta_H = H(c_t | c_{t-1}) - H(c_{t-1} | c_t)
    INSIDE words (excluding spaces, padded with word boundaries '^' and '$').
    Also measures onset vs coda consonant-cluster lengths (English/Latin have distinct onset vs coda patterns!).
    """
    fwd_bi = Counter()
    bwd_bi = Counter()
    c1_fwd = Counter()
    c1_bwd = Counter()
    onset_lens = []
    coda_lens = []
    vowels = set("aeiouy")

    for w in words:
        w = re.sub(r"[^a-z]", "", w.lower())
        if len(w) < 3:
            continue
        pw = "^" + w + "$"
        for i in range(len(pw) - 1):
            a, b = pw[i], pw[i + 1]
            fwd_bi[(a, b)] += 1
            c1_fwd[a] += 1
            bwd_bi[(b, a)] += 1
            c1_bwd[b] += 1
        # Initial consonant cluster length vs final consonant cluster length
        o = 0
        while o < len(w) and w[o] not in vowels:
            o += 1
        c = 0
        while c < len(w) and w[len(w) - 1 - c] not in vowels:
            c += 1
        if o < len(w):  # skip all-consonant abbreviations like 'ds'
            onset_lens.append(o)
            coda_lens.append(c)

    def cond_H(bi, uni):
        tot = sum(bi.values())
        return -sum((v / tot) * math.log2(v / uni[k[0]]) for k, v in bi.items())

    h_fwd = cond_H(fwd_bi, c1_fwd)
    h_bwd = cond_H(bwd_bi, c1_bwd)
    return {
        "H_fwd": round(h_fwd, 4),
        "H_bwd": round(h_bwd, 4),
        "delta_H_fwd_minus_bwd": round(h_fwd - h_bwd, 4),
        "mean_onset_cluster": round(float(np.mean(onset_lens)), 3) if onset_lens else 0.0,
        "mean_coda_cluster": round(float(np.mean(coda_lens)), 3) if coda_lens else 0.0,
        "coda_minus_onset": round(float(np.mean(coda_lens) - np.mean(onset_lens)), 3) if onset_lens else 0.0,
    }


def analyze_alphabet_21(letters):
    """Forensic audit of the 21 Enochian letter names & sequence vs Hebrew, Greek, and Latin."""
    # Known historical parallels for the 21 Enochian letter names
    hebrew_names = ["aleph", "beth", "gimel", "daleth", "he", "vav", "zayin", "cheth", "teth", "yod", "kaph", "lamed", "mem", "nun", "samekh", "ayin", "pe", "tsadi", "qoph", "resh", "shin", "tav"]
    greek_names = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta", "iota", "kappa", "lambda", "mu", "nu", "xi", "omicron", "pi", "rho", "sigma", "tau", "upsilon", "phi", "chi", "psi", "omega"]

    rows = []
    exact_heb_matches = 0
    for ch, info in letters.items():
        title = info.get("title", "")
        eng = info.get("english", ch)
        # Find closest Hebrew & Greek letter name by phonetic edit similarity
        best_h = max(hebrew_names, key=lambda h: norm_edit_sim(title.lower(), h))
        best_h_sim = round(norm_edit_sim(title.lower(), best_h), 3)
        best_g = max(greek_names, key=lambda g: norm_edit_sim(title.lower(), g))
        best_g_sim = round(norm_edit_sim(title.lower(), best_g), 3)
        # Also check whether the Enochian letter name starts with its OWN phonetic value (acrophony — like Hebrew/Greek!)
        acrophonic = (title.lower()[0] == ch.lower()) or (ch == "C" and title.lower()[0] in ("c", "k")) or (ch == "I" and title.lower()[0] in ("i", "g", "y"))
        if best_h_sim >= 0.45:
            exact_heb_matches += 1
        rows.append({
            "letter": ch, "title": title, "english": eng, "gematria": info.get("gematria"),
            "acrophonic": acrophonic, "closest_hebrew": f"{best_h}({best_h_sim})", "closest_greek": f"{best_g}({best_g_sim})"
        })
    n_acro = sum(1 for r in rows if r["acrophonic"])
    return {
        "n_letters": len(rows),
        "acrophonic_count": n_acro,
        "acrophonic_pct": round(100.0 * n_acro / len(rows), 1),
        "strong_hebrew_name_echoes": exact_heb_matches,
        "letters": rows,
    }


def run_self_test():
    """Verify (1) synthetic disguised-English positive control scores z > +8 sigma, (2) directional test flips sign cleanly on reversed English."""
    # Positive control: take 150 concepts, disguise English word by replacing vowels with 'a'/'o' and appending 'z'
    eng_words = list(PARALLEL_CONCEPTS.keys())[:120]
    syn_pairs = [(re.sub(r"[aeiou]", "o", w) + "z", w) for w in eng_words]
    pos = perm_cognate_test(syn_pairs, n_perm=500)
    assert pos["phon_sim"]["z"] > 8.0, f"Positive control too weak: {pos['phon_sim']}"

    # Directionality control on John Dee's own 1584 English
    dee_sample = [w for w in DEE_ENG[:12000] if len(w) >= 3]
    fwd = directional_asymmetry(dee_sample)
    rev = directional_asymmetry([w[::-1] for w in dee_sample])
    assert abs(fwd["delta_H_fwd_minus_bwd"] + rev["delta_H_fwd_minus_bwd"]) < 0.002, "Direction symmetry bug!"
    assert fwd["coda_minus_onset"] * rev["coda_minus_onset"] < 0, f"Onset/coda sign flip failed! fwd={fwd['coda_minus_onset']}, rev={rev['coda_minus_onset']}"
    print(f"SELF-TEST PASS: Disguised-English positive control z={pos['phon_sim']['z']:+.2f}s; 1584 Dee English fwd delta_H={fwd['delta_H_fwd_minus_bwd']:+.4f} vs rev={rev['delta_H_fwd_minus_bwd']:+.4f}, coda-onset={fwd['coda_minus_onset']:+.3f} vs {rev['coda_minus_onset']:+.3f}.")


def run():
    run_self_test()
    dictionary = CORPUS["dictionary"]
    calls = CORPUS["calls"]
    call_toks = [t for c in calls for t in c["tokens"]]
    uniq_call_toks = sorted(set(call_toks))

    # 1. Direct English gloss test across ALL single-word/primary glosses in dictionary (filtering to words appearing in Calls or genuine Dee sources)
    eng_pairs = []
    # Also map to 6-language parallel concept pairs!
    lang_pairs = {"English_concept": [], "Latin": [], "Hebrew": [], "Greek": [], "Welsh": [], "Finnish_NEG_CTRL": []}
    seen_enoch = set()

    for word, info in dictionary.items():
        w = info["norm"]
        if len(w) < 3 or w in seen_enoch or not info["meanings"]:
            continue
        # Only test authentic Dee Call/Sloane lemmas (or full dict — track both!)
        # Extract primary content word from meaning
        m0 = info["meanings"][0].lower()
        # Strip articles/prepositions to get headword
        stop = {"the", "a", "an", "to", "of", "in", "be", "is", "are", "which", "that", "who", "whose", "thy", "your", "my", "our", "his", "her", "their", "ye", "you", "thou", "he", "she", "it", "they", "we", "i", "oh", "o"}
        mwords = [gw for gw in re.findall(r"[a-z]+", m0) if len(gw) >= 3]
        head = next((gw for gw in mwords if gw not in stop), mwords[0] if mwords else None)
        if head and len(head) >= 3:
            eng_pairs.append((w, head))
            seen_enoch.add(w)
        # Check if any meaning word hits our 6-language parallel concept table
        for gw in re.findall(r"[a-z]+", " ".join(info["meanings"]).lower()):
            if gw in PARALLEL_CONCEPTS:
                lat, heb, grk, wel, fin = PARALLEL_CONCEPTS[gw]
                lang_pairs["English_concept"].append((w, gw))
                lang_pairs["Latin"].append((w, lat))
                lang_pairs["Hebrew"].append((w, heb))
                lang_pairs["Greek"].append((w, grk))
                lang_pairs["Welsh"].append((w, wel))
                lang_pairs["Finnish_NEG_CTRL"].append((w, fin))
                break

    print("\n=== WORKSTREAM 3: 6-LANGUAGE ROOT-LEAKAGE PERMUTATION SUITE (N=1,000) ===")
    full_eng_res = perm_cognate_test(eng_pairs, n_perm=1000)
    print(f"  ALL Dict Glosses -> Direct English (n={full_eng_res['n_pairs']}): init z={full_eng_res['init_match']['z']:+.2f}s ({full_eng_res['init_match']['obs']*100:.1f}% vs {full_eng_res['init_match']['null_mu']*100:.1f}%) | phon z={full_eng_res['phon_sim']['z']:+.2f}s | cons z={full_eng_res['cons_sim']['z']:+.2f}s")

    lang_results = {"ALL_Direct_English": full_eng_res}
    for lname, pairs in lang_pairs.items():
        res = perm_cognate_test(pairs, n_perm=1000)
        lang_results[lname] = res
        print(f"  {lname:<18} (n={res['n_pairs']:3d}): init z={res['init_match']['z']:+.2f}s ({res['init_match']['obs']*100:4.1f}% vs {res['init_match']['null_mu']*100:4.1f}%) | phon z={res['phon_sim']['z']:+.2f}s | cons z={res['cons_sim']['z']:+.2f}s")

    # Verify negative control calibration!
    fin_z = abs(lang_results["Finnish_NEG_CTRL"]["phon_sim"]["z"])
    assert fin_z < 2.5, f"Negative control Finnish inflated! z={fin_z}"
    print(f"  [CALIBRATION OK] Finnish negative control phon_sim z = {lang_results['Finnish_NEG_CTRL']['phon_sim']['z']:+.2f}s (|z| < 2.5s)")

    # 2. Acoustic Filter, Entropies & Unpronounceable Consonant Cluster Rate
    enoch_letters = Counter("".join(call_toks))
    dee_sample = [w for w in DEE_ENG[:15000] if len(w) >= 1]
    dee_letters = Counter("".join(dee_sample))
    hild_words = []
    if os.path.exists(HILDEGARD_PATH):
        hj = json.load(open(HILDEGARD_PATH, encoding="utf-8"))
        items = hj.values() if isinstance(hj, dict) else hj
        for it in items:
            if isinstance(it, dict):
                w = it.get("word") or it.get("lingua") or it.get("ignota") or ""
                w = re.sub(r"[^a-z]", "", w.lower())
                if w:
                    hild_words.append(w)

    def vowel_ratio(ws):
        s = "".join(ws)
        return round(100.0 * sum(1 for c in s if c in "aeiouy") / max(1, len(s)), 2)

    def cluster3_rate(ws):
        # Fraction of words containing >=3 consecutive non-vowels (excluding y)
        return round(100.0 * sum(1 for w in ws if re.search(r"[^aeiouy]{3,}", w)) / max(1, len(ws)), 2)

    def no_vowel_rate(ws):
        return round(100.0 * sum(1 for w in ws if not re.search(r"[aeiouy]", w)) / max(1, len(ws)), 2)

    ent_enoch = char_entropies(call_toks)
    ent_dee = char_entropies(dee_sample)
    ent_hild = char_entropies(hild_words) if hild_words else None

    # Letter boost/suppression ratio: Enochian Calls vs John Dee's 1584 English
    tot_e = sum(enoch_letters.values())
    tot_d = sum(dee_letters.values())
    letter_ratios = []
    for ch in "abcdefghijklmnopqrstuvwxyz":
        pe = enoch_letters[ch] / tot_e
        pd = max(1e-5, dee_letters[ch] / tot_d)
        letter_ratios.append((ch, round(pe * 100, 2), round(pd * 100, 2), round(pe / pd, 2)))
    letter_ratios.sort(key=lambda x: x[3], reverse=True)

    # 3. Backwards-Dictation Directional Asymmetry
    dir_enoch = directional_asymmetry(call_toks)
    dir_enoch_uniq = directional_asymmetry(uniq_call_toks)
    dir_dee = directional_asymmetry(dee_sample)
    dir_dee_rev = directional_asymmetry([w[::-1] for w in dee_sample])
    dir_hild = directional_asymmetry(hild_words) if hild_words else None

    # 4. 21-Letter Alphabet Forensics
    alpha21 = analyze_alphabet_21(CORPUS["letters"])

    print("\n=== ACOUSTIC FILTER & INFORMATION THEORY ===")
    print(f"  Enochian Calls:  {ent_enoch} | vowels={vowel_ratio(call_toks)}% | 3+cons={cluster3_rate(call_toks)}% | vowelless={no_vowel_rate(call_toks)}%")
    print(f"  Dee 1584 Eng:    {ent_dee} | vowels={vowel_ratio(dee_sample)}% | 3+cons={cluster3_rate(dee_sample)}% | vowelless={no_vowel_rate(dee_sample)}%")
    if hild_words:
        print(f"  Hildegard (n={len(hild_words)}): {ent_hild} | vowels={vowel_ratio(hild_words)}% | 3+cons={cluster3_rate(hild_words)}% | vowelless={no_vowel_rate(hild_words)}%")
    print("  Most BOOSTED letters vs Dee 1584 English:", letter_ratios[:6])
    print("  Most SUPPRESSED letters vs Dee 1584 Eng: ", letter_ratios[-6:])

    print("\n=== BACKWARDS-DICTATION DIRECTIONAL ASYMMETRY ===")
    print(f"  Dee 1584 Eng FWD:  delta_H={dir_dee['delta_H_fwd_minus_bwd']:+.4f} | onset={dir_dee['mean_onset_cluster']} coda={dir_dee['mean_coda_cluster']} (coda-onset={dir_dee['coda_minus_onset']:+.3f})")
    print(f"  Dee 1584 Eng REV:  delta_H={dir_dee_rev['delta_H_fwd_minus_bwd']:+.4f} | onset={dir_dee_rev['mean_onset_cluster']} coda={dir_dee_rev['mean_coda_cluster']} (coda-onset={dir_dee_rev['coda_minus_onset']:+.3f})")
    print(f"  Enochian Calls:    delta_H={dir_enoch['delta_H_fwd_minus_bwd']:+.4f} | onset={dir_enoch['mean_onset_cluster']} coda={dir_enoch['mean_coda_cluster']} (coda-onset={dir_enoch['coda_minus_onset']:+.3f})")
    print(f"  Enochian Unique:   delta_H={dir_enoch_uniq['delta_H_fwd_minus_bwd']:+.4f} | onset={dir_enoch_uniq['mean_onset_cluster']} coda={dir_enoch_uniq['mean_coda_cluster']} (coda-onset={dir_enoch_uniq['coda_minus_onset']:+.3f})")
    if dir_hild:
        print(f"  Hildegard Ignota:  delta_H={dir_hild['delta_H_fwd_minus_bwd']:+.4f} | onset={dir_hild['mean_onset_cluster']} coda={dir_hild['mean_coda_cluster']} (coda-onset={dir_hild['coda_minus_onset']:+.3f})")

    print("\n=== 21-LETTER ENOCHIAN ALPHABET FORENSICS ===")
    print(f"  Acrophonic letter names: {alpha21['acrophonic_count']}/21 ({alpha21['acrophonic_pct']}%) | Strong Hebrew name echoes: {alpha21['strong_hebrew_name_echoes']}/21")
    for r in alpha21["letters"]:
        print(f"    {r['letter']} -> {r['title']:<7} (eng={r['english']:<4} gem={str(r['gematria']):>3} acro={str(r['acrophonic']):<5} heb={r['closest_hebrew']:<14} grk={r['closest_greek']})")

    rep = {
        "cognate_tests": lang_results,
        "entropies": {"enochian_calls": ent_enoch, "dee_1584_english": ent_dee, "hildegard": ent_hild},
        "phonotactics": {
            "enochian_calls": {"vowel_pct": vowel_ratio(call_toks), "cluster3_pct": cluster3_rate(call_toks), "vowelless_pct": no_vowel_rate(call_toks)},
            "dee_1584_english": {"vowel_pct": vowel_ratio(dee_sample), "cluster3_pct": cluster3_rate(dee_sample), "vowelless_pct": no_vowel_rate(dee_sample)},
            "hildegard": {"vowel_pct": vowel_ratio(hild_words), "cluster3_pct": cluster3_rate(hild_words), "vowelless_pct": no_vowel_rate(hild_words)} if hild_words else None,
        },
        "letter_ratios_vs_dee_english": letter_ratios,
        "directional_asymmetry": {
            "dee_fwd": dir_dee, "dee_rev": dir_dee_rev,
            "enochian_calls": dir_enoch, "enochian_unique": dir_enoch_uniq, "hildegard": dir_hild
        },
        "alphabet_21": alpha21,
    }
    json.dump(rep, open(OUT_PATH, "w", encoding="utf-8"), indent=2)


if __name__ == "__main__":
    if "--self-test" in sys.argv or "--direction-test" in sys.argv:
        run_self_test()
    else:
        run()
